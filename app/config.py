"""Validated configuration loading with environment overrides."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Config:
    name: str = "app"
    concurrency: int = 2
    verbose: bool = False
    features: tuple[str, ...] = field(default_factory=tuple)


def _validate(raw: dict) -> Config:
    name = raw.get("name", "app")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("config.name must be a non-empty string")
    concurrency = int(raw.get("concurrency", 2))
    if not 1 <= concurrency <= 32:
        raise ValueError("config.concurrency must be between 1 and 32")
    verbose = bool(raw.get("verbose", False))
    features = tuple(str(f) for f in raw.get("features", []))
    return Config(name=name.strip(), concurrency=concurrency, verbose=verbose, features=features)


def load_config(path: str | Path | None = None, env: dict[str, str] | None = None) -> Config:
    env = env if env is not None else os.environ
    raw: dict = {}
    if path and Path(path).exists():
        try:
            raw = json.loads(Path(path).read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON in {path}: {exc}") from exc
    if env.get("APP_CONCURRENCY"):
        raw["concurrency"] = env["APP_CONCURRENCY"]
    if env.get("APP_VERBOSE") in ("1", "true"):
        raw["verbose"] = True
    return _validate(raw)
