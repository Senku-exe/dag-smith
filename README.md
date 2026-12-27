# dag-smith

[![CI](https://github.com/Senku-exe/dag-smith/actions/workflows/ci.yml/badge.svg)](https://github.com/Senku-exe/dag-smith/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8?style=flat-square)](LICENSE)
[![Zero Dependency](https://img.shields.io/badge/Dependencies-Zero-34d399?style=flat-square)](pyproject.toml)

Deterministic task DAG planner with Kahn cycle detection, Critical Path Method (CPM), wave scheduling, and Mermaid export.

Part of the [**Senku.exe**](https://github.com/Senku-exe) open-source scientific & agentic software engineering lab.

## Features

- Validates task dependency graphs and rejects cycles cleanly via Kahn's topological sort.
- Computes exact CPM schedule: earliest start/finish (`ES`/`EF`), latest start/finish (`LS`/`LF`), slack, and **critical path**.
- Produces parallel execution wave levels for CI pipelines and multi-agent orchestrators.
- Renders clean **Mermaid flowchart** diagrams with critical-path highlighting.

## Quick Start

```bash
git clone https://github.com/Senku-exe/dag-smith.git
cd dag-smith
PYTHONPATH=src python -m dag_smith --help
```

### Example

```bash
PYTHONPATH=src python -m dag_smith plan tasks.json --mermaid
```

## Run Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
