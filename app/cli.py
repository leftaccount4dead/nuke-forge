"""Command-line entry point for Nuke-forge."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .config import load_config


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="nuke-forge", description="Python Discord server admin CLI — Rich TUI, 39 commands. Educational use on your own servers only.")
    parser.add_argument("--config", help="path to a JSON configuration file")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--json", action="store_true", help="emit machine-readable output")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        config = load_config(args.config)
    except ValueError as exc:
        print(f"configuration error: {exc}", file=sys.stderr)
        return 2
    payload = {"name": config.name, "concurrency": config.concurrency, "features": list(config.features)}
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"{config.name}: {len(config.features)} feature(s), concurrency={config.concurrency}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
