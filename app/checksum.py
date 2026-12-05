"""Content hashing and duplicate detection."""

from __future__ import annotations

import hashlib
from collections import defaultdict
from pathlib import Path


def hash_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def hash_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicates(entries: list[tuple[str, str]]) -> list[list[str]]:
    buckets: dict[str, list[str]] = defaultdict(list)
    for path, digest in entries:
        buckets[digest].append(path)
    return [paths for paths in buckets.values() if len(paths) > 1]
