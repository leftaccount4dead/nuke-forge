import unittest

from app.checksum import find_duplicates, hash_bytes
from app.config import load_config
from app.retry import with_retry


class ConfigTests(unittest.TestCase):
    def test_defaults(self):
        config = load_config(None, {})
        self.assertEqual(config.name, "app")
        self.assertEqual(config.concurrency, 2)

    def test_rejects_bad_concurrency(self):
        with self.assertRaises(ValueError):
            load_config(None, {"APP_CONCURRENCY": "99"})


class ChecksumTests(unittest.TestCase):
    def test_hash_is_stable(self):
        self.assertEqual(
            hash_bytes(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_duplicates(self):
        self.assertEqual(find_duplicates([("a", "1"), ("b", "2"), ("c", "1")]), [["a", "c"]])


class RetryTests(unittest.TestCase):
    def test_retries_until_success(self):
        calls = []

        def operation(attempt):
            calls.append(attempt)
            if attempt < 3:
                raise RuntimeError("transient")
            return "ok"

        self.assertEqual(with_retry(operation, base_delay=0, sleep=lambda _s: None), "ok")
        self.assertEqual(len(calls), 3)


if __name__ == "__main__":
    unittest.main()
