import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

from recovery import Api, check_record, checksum, stats


class RecoveryTests(unittest.TestCase):
    def test_nearest_rank(self):
        self.assertEqual(stats(range(100, 0, -1), 2),
                         dict(requests=100, requests_per_second=50, p50_ms=50, p95_ms=95, p99_ms=99))

    def test_stale_success_is_rejected(self):
        api = Mock()
        api.call.return_value = {"title": "old"}
        with self.assertRaises(ValueError):
            check_record(api, "/resource", "title", "new", 0)

    def test_two_languages(self):
        api = Mock()
        api.call.return_value = {"title": "ok"}
        for index in (0, 1):
            check_record(api, "/resource", "title", "ok", index)
        self.assertEqual([call.kwargs["language"] for call in api.call.call_args_list], ["en-US", "ar-OM"])

    def test_corruption_and_rename(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            record = root / "data"
            record.write_bytes(b"sample")
            baseline = checksum(root)
            record.write_bytes(b"sampLe")
            self.assertNotEqual(baseline, checksum(root))
            record.write_bytes(b"sample")
            record.rename(root / "other")
            self.assertNotEqual(baseline, checksum(root))

    def test_empty_token_is_rejected(self):
        api = Api(1)
        api.call = Mock(return_value={"accessToken": ""})
        with self.assertRaises(ValueError):
            api.login("fixture")


if __name__ == "__main__":
    unittest.main()
