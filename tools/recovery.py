"""Run one local Ghayl Release API on disposable data and verify recovery."""
import argparse
import concurrent.futures
import contextlib
import hashlib
import http.client
import json
import math
import os
from pathlib import Path
import secrets
import shutil
import socket
import subprocess
import tempfile
import time
import uuid

APPS = {"stack": "GhaylStack", "ai": "GhaylAI", "fleet": "GhaylFleet"}
HOST = "127.0.0.1"


def port():
    with socket.socket() as sock:
        sock.bind((HOST, 0))
        return sock.getsockname()[1]


def invoke(command, **options):
    subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                   check=True, timeout=180, **options)


@contextlib.contextmanager
def cluster(bin_dir, data, db_port):
    ctl = str(bin_dir / ("pg_ctl.exe" if os.name == "nt" else "pg_ctl"))
    cmd = [ctl, "-D", str(data), "-w"]
    try:
        invoke(cmd + ["-l", str(data.parent / "pg.log"), "-o",
                      f"-h {HOST} -p {db_port}", "start"])
        yield
    finally:
        if (data / "postmaster.pid").exists():
            invoke(cmd + ["-m", "fast", "stop"])


class Api:
    def __init__(self, number):
        self.port = number
        self.token = None

    def call(self, path, payload=None, expected=200, language="ar-OM"):
        headers = {"Accept": "application/json", "tenant": "root",
                   "Accept-Language": language, "X-Ghayl-App": "admin"}
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        body = None
        if payload is not None:
            headers["Content-Type"] = "application/json"
            body = json.dumps(payload).encode()
        conn = http.client.HTTPConnection(HOST, self.port, timeout=10)
        try:
            conn.request("POST" if body else "GET", path, body, headers)
            response = conn.getresponse()
            if response.status != expected:
                raise RuntimeError(f"{path.split('/')[3:4]} expected HTTP {expected}, got {response.status}")
            raw = response.read(1024 * 1024 + 1)
            if len(raw) > 1024 * 1024:
                raise ValueError("excessive response size")
            if expected == 200 and path != "/health/live":
                return json.loads(raw)
        finally:
            conn.close()

    def login(self, password):
        self.token = self.call("/api/v1/identity/token/issue",
                               dict(email="admin@root.com", password=password))["accessToken"]
        if not self.token:
            raise ValueError("empty token")

    def seed(self, name, marker):
        if name == "stack":
            base = "/api/v1/tickets"
            key = self.call(base, dict(title=marker))
            field = "title"
        elif name == "fleet":
            base = "/api/v1/fleet/vehicles"
            vehicle = self.call(base, dict(code=marker, registration="TEST-001", make="Demo",
                                           model="Acceptance", year=2026, odometerKm=1000))
            key, field = vehicle["id"], "code"
        else:
            root = "/api/v1/knowledge"
            group = self.call(root + "/collections", dict(name="Recovery", visibility="private",
                             description="Disposable fixture", allowedUserIds=[]))
            doc = self.call(root + "/collections/" + group["id"] + "/documents/text",
                            dict(title=marker, text="مستند اختبار للاستعادة. Synthetic recovery record."))
            key, field, base = doc["id"], "title", root + "/documents"
        return f"{base}/{uuid.UUID(key)}", field


@contextlib.contextmanager
def server(root, product, conn, password, signing_key):
    api = Api(port())
    env = {k: v for k, v in os.environ.items() if "__" not in k and
           not k.upper().startswith(("PG", "ASPNETCORE_", "DOTNET_"))}
    env.update(DOTNET_ENVIRONMENT="Development", ASPNETCORE_ENVIRONMENT="Development",
               ASPNETCORE_URLS=f"http://{HOST}:{api.port}", DatabaseOptions__ConnectionString=conn,
               DatabaseOptions__Provider="POSTGRESQL", Seed__DefaultAdminPassword=password,
               Seed__Demo="false", JwtOptions__SigningKey=signing_key, CachingOptions__Redis="",
               AWS_EC2_METADATA_DISABLED="true", Knowledge__Retrieval__Mode="lexical",
               OpenTelemetryOptions__Exporter__Otlp__Enabled="false",
               HangfireOptions__Username="admin", HangfireOptions__Password=secrets.token_hex(24))
    for role in ("DbMigrator", "Api"):
        name = product + "." + role
        folder = root / "src" / "Host" / name / "bin/Release/net11.0"
        cmd = ["dotnet", name + ".dll"]
        if not (folder / cmd[1]).is_file():
            raise FileNotFoundError("Build " + name + " in Release first")
        if role == "DbMigrator":
            invoke(cmd + ["apply", "--seed"], env=env, cwd=folder)
        else:
            proc = subprocess.Popen(cmd, env=env, cwd=folder, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL)
    try:
        deadline = time.monotonic() + 90
        while time.monotonic() < deadline:
            if proc.poll() is not None:
                raise RuntimeError("API stopped before readiness")
            try:
                api.call("/health/live")
                break
            except (OSError, http.client.HTTPException, RuntimeError):
                time.sleep(.4)
        else:
            raise TimeoutError("API readiness")
        yield api
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()


def check_record(api, path, field, marker, index):
    start = time.perf_counter()
    record = api.call(path, language="ar-OM" if index % 2 else "en-US")
    if record.get(field) != marker:
        raise ValueError("record did not match fixture")
    return (time.perf_counter() - start) * 1000


def stats(times, seconds):
    times = sorted(times)
    return {"requests": len(times), "requests_per_second": round(len(times) / seconds, 2),
            **{f"p{q}_ms": round(times[math.ceil(len(times) * q / 100) - 1], 2)
               for q in (50, 95, 99)}}


def checksum(root):
    hashes = {}
    for file in root.rglob("*"):
        if file.is_symlink():
            raise ValueError("unexpected link in temporary cluster")
        if file.is_file():
            with file.open("rb") as stream:
                hashes[file.relative_to(root)] = hashlib.file_digest(stream, "sha256").digest()
    return hashes


def exercise(args, scratch):
    data, restored = scratch / "original", scratch / "restored"
    db_port = port()
    db_key = secrets.token_hex(24)
    admin = secrets.token_urlsafe(24) + "aA1!"
    signer = secrets.token_hex(48)
    marker = "QA-" + secrets.token_hex(5).upper()
    pwfile = scratch / "pw"
    pwfile.write_text(db_key, encoding="ascii")
    pwfile.chmod(0o600)
    initdb = args.pg_bin / ("initdb.exe" if os.name == "nt" else "initdb")
    invoke([str(initdb), "-D", str(data), "-U", "qa", "--auth=scram-sha-256",
            "--pwfile=" + str(pwfile), "--encoding=UTF8", "--locale=C"])
    pwfile.unlink()
    conn = (f"Host={HOST};Port={db_port};Database=postgres;Username=qa;"
            f"Password={db_key};GSS Encryption Mode=Disable")
    config = args.repo, APPS[args.app], conn, admin, signer
    with cluster(args.pg_bin, data, db_port), server(*config) as api:
        api.login(admin)
        path, field = api.seed(args.app, marker)
        check_record(api, path, field, marker, 0)
        with concurrent.futures.ThreadPoolExecutor(args.workers) as pool:
            start = time.perf_counter()
            times = list(pool.map(lambda i: check_record(api, path, field, marker, i),
                                  range(args.requests)))
            result = stats(times, time.perf_counter() - start)
    # Copy only the stopped, newly created cluster. No existing DB is accepted.
    start = time.perf_counter()
    original = checksum(data)
    shutil.copytree(data, restored)
    if not original or original != checksum(restored):
        raise ValueError("cold copy verification failed")
    with cluster(args.pg_bin, restored, db_port), server(*config) as api:
        api.call(path, expected=401)
        api.login(admin)
        check_record(api, path, field, marker, 1)
        result.update(recovery_seconds=round(time.perf_counter() - start, 2),
                      cold_copy_verified=True, anonymous_status=401, restored_record_verified=True)
    return dict(app=args.app, workers=args.workers, **result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("app", choices=APPS)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--pg-bin", required=True, type=Path)
    parser.add_argument("--requests", type=int, default=100)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--max-p95-ms", type=int)
    args = parser.parse_args()
    args.pg_bin = args.pg_bin.resolve()
    if not 1 <= args.workers <= 16 or not args.workers <= args.requests <= 180:
        parser.error("Use 1–16 workers and between workers and 180 requests")
    if args.max_p95_ms is not None and args.max_p95_ms < 1:
        parser.error("Expected positive latency budget")
    with tempfile.TemporaryDirectory(prefix="ghayl-check-") as d:
        result = exercise(args, Path(d))
    result["passed"] = args.max_p95_ms is None or result["p95_ms"] <= args.max_p95_ms
    print(json.dumps(result))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
