"""Prove a synthetic record survives logical restore into a fresh PostgreSQL container."""
import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import time

from recovery import APPS, HOST, check_record, server

# Pin the multi-platform manifest. No pulls, repository mounts or existing databases.
IMAGE = 'postgres@sha256:160c9d77c84f677c94b26bd4756374f9e5a482a2d225b727776e4d8ad864bf58'


def docker(*args, stdin=None, env=None, wait=120):
    # Output may contain the synthetic DB. Do not print it or include it in diagnostics.
    return subprocess.run(['docker', *args], input=stdin, env=env, timeout=wait,
                          check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout


def local_engine():
    if os.environ.get("DOCKER_HOST"):
        raise ValueError("Use a local Docker context with DOCKER_HOST unset")
    endpoint = docker('context', 'inspect', '--format', '{{.Endpoints.docker.Host}}').decode().strip()
    if not endpoint.startswith(('unix:///', 'npipe:////./pipe/')):
        raise ValueError('Local Docker Desktop or a local Unix socket is required')
    docker('image', 'inspect', '--format', '{{.Id}}', IMAGE)


def loopback_port(raw):
    found = re.fullmatch(r'127\.0\.0\.1:(\d{1,5})', raw.strip())
    if not found or not 0 < int(found[1]) <= 65535:
        raise ValueError('Expected a single loopback-only port')
    return int(found[1])


def db_command(container, tool, *args, stdin=None):
    return docker('exec', '-i', container, tool, '-U', 'qa', '-d', 'postgres', *args, stdin=stdin)


@contextmanager
def temporary_database():
    password = secrets.token_hex(32)
    container = docker('run', '--rm', '-d', '--pull=never',
                       '--label', 'ghayl.check=logical-restore',
                       '--publish', HOST + '::5432',
                       '--mount', 'type=tmpfs,destination=/var/lib/postgresql',
                       '--env', 'POSTGRES_USER=qa', '--env', 'POSTGRES_DB=postgres',
                       '--env', 'POSTGRES_PASSWORD', IMAGE,
                       env={**os.environ, 'POSTGRES_PASSWORD':password}).decode().strip()
    if not re.fullmatch('[0-9a-f]{64}', container):
        raise RuntimeError('Docker returned an unexpected container identifier')
    try:
        port = loopback_port(docker('port', container, '5432/tcp').decode())
        for _ in range(90):
            # The entrypoint briefly starts a Unix-socket-only initialization server.
            try:
                docker('exec', container, 'pg_isready', '-h', HOST, '-U', 'qa', '-d', 'postgres', wait=8)
                break
            except subprocess.CalledProcessError:
                time.sleep(1)
        else:
            raise TimeoutError('Temporary PostgreSQL failed to start')
        version = db_command(container, 'psql', '-Atc', 'show server_version_num').strip()
        if version != b'180007':
            raise ValueError('Expected PostgreSQL 18.7')
        connection = (f'Host={HOST};Port={port};Database=postgres;Username=qa;Password={password};'
                      'GSS Encryption Mode=Disable;Pooling=false')
        yield container, connection
    finally:
        # Only the full identifier returned by this call's successful docker run.
        docker('stop', '--time=12', container, wait=40)


def exercise(app, repo):
    product = APPS[app]
    admin = secrets.token_urlsafe(24) + 'aA1!'
    signer = secrets.token_hex(48)
    marker = 'QA-' + secrets.token_hex(5).upper()
    with temporary_database() as (original, connection):
        with server(repo, product, connection, admin, signer) as api:
            api.login(admin)
            path, field = api.seed(app, marker)
            check_record(api, path, field, marker, 0)
        backup = db_command(original, 'pg_dump', '--format=custom', '--no-owner', '--no-acl')
        if not backup.startswith(b'PGDMP'):
            raise ValueError('Expected a PostgreSQL custom archive')
    with temporary_database() as (restored, connection):
        if original == restored:
            raise RuntimeError('Expected a newly initialized cluster')
        db_command(restored, 'pg_restore', '--single-transaction', '--exit-on-error',
                   '--no-owner', '--no-acl', stdin=backup)
        with server(repo, product, connection, admin, signer) as api:
            api.call(path, expected=401)
            api.login(admin)
            check_record(api, path, field, marker, 1)
    return {'app':app, 'postgres':'18.7', 'logical_restore':True,
            'anonymous_status':401, 'restored_record_verified':True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('app', choices=APPS)
    parser.add_argument('--repo', type=Path, required=True)
    args = parser.parse_args()
    local_engine()
    print(json.dumps(exercise(args.app, args.repo.resolve())))


if __name__ == '__main__':
    main()
