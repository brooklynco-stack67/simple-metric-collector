# simple-metric-collector

> Lightweight Python CLI utility (4149b4) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/brooklynco-stack67/simple-metric-collector.git
cd simple-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "cache; pulse; delta"
metric-collector --verbose
```

## Highlights

- Build `0.2.0` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 brooklynco-stack67.
