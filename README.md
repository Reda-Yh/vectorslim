# VectorSlim — Zero-Downtime Embedding Dimension & Cost Shrinker

[![CI](https://github.com/Reda-Yh/vectorslim/actions/workflows/ci.yml/badge.svg)](https://github.com/Reda-Yh/vectorslim/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)

> Matryoshka truncation + binary quantization benchmark tool showing exact recall vs. RAM savings.

## Live Terminal Demo

```bash
$ vectorslim scan .
{
  "target": ".",
  "risk_score": 0,
  "security_grade": "A",
  "findings": []
}
```

## Problem Solved

Storing 1536-dim or 3072-dim embeddings blows up vector DB RAM and cloud bills.

## Key Features

- **Zero-config CLI entrypoint with rich terminal output**
- **Interactive recall-vs-memory Pareto chart on your own dataset in 1 command.**
- **JSON & Markdown report export for CI/CD integration**
- **WOW Feature:** Interactive recall-vs-memory Pareto chart on your own dataset in 1 command.
- **Zero Dependencies:** Pure Python 3.12+ standard library, fast CI execution.

## Quick Install

```bash
git clone https://github.com/Reda-Yh/vectorslim.git
cd vectorslim
pip install -e .
vectorslim scan .
```

## Usage Example

```python
from vectorslim.core import analyze_target

report = analyze_target(".")
print(report.to_dict())
```

## Architecture

```mermaid
flowchart LR
  CLI[CLI / Python API] --> Core[Analyzer Engine]
  Core --> Scorer[Metrics & Scoring]
  Scorer --> Report[Markdown / JSON Output]
```

## Comparison with Alternatives

| Capability | vectorslim | Typical Legacy Scripts |
|---|---|---|
| Zero-config CLI (`vectorslim scan`) | Yes | Manual config required |
| Automated CI & Pytest suite | Included | DIY |
| JSON output for CI/CD gates | Built-in | Ad-hoc |

## Roadmap

- v0.1: Core CLI + JSON/Markdown output + unit tests
- v0.2: GitHub Action integration & PR comment bot
- v0.3: Interactive web dashboard & plugin ecosystem

## Contributing

Contributions are welcome! Please open an issue or submit a pull request with passing `pytest` and `ruff` checks.

## License

MIT
