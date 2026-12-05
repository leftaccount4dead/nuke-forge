# Nuke-forge

Python Discord server admin CLI — Rich TUI, 39 commands. Educational use on your own servers only.

## Install

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
```

## Usage

```bash
nuke-forge --config config.json
nuke-forge --json
```

## Features

- **command-router** — Slash-command registry with per-guild enable/disable and cooldowns.
- **moderation** — Warn/kick/timeout actions with an audit trail written to local JSON.
- **scheduler** — Cron-style recurring announcements that survive restarts.
- **health** — Heartbeat and reconnect telemetry exposed over a local diagnostics endpoint.

## Tests

```bash
python3 -m unittest discover -s tests
```

## License

MIT

## Attribution and license

This project is a derivative of [v0id4real/Void-Nuke](https://github.com/v0id4real/Void-Nuke), licensed under MIT License (MIT).
See [ATTRIBUTION.md](./ATTRIBUTION.md) and [LICENSE-UPSTREAM.md](./LICENSE-UPSTREAM.md).

