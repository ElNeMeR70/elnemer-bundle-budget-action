# ElNeMeR Frontend & Binary Gzip Size Budget Guard (`elnemer-bundle-budget-action@v1`)

[![CI](https://github.com/ElNeMeR70/elnemer-bundle-budget-action/actions/workflows/ci.yml/badge.svg)](https://github.com/ElNeMeR70/elnemer-bundle-budget-action/actions)
[![Release](https://img.shields.io/github/v/release/ElNeMeR70/elnemer-bundle-budget-action)](https://github.com/ElNeMeR70/elnemer-bundle-budget-action/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-0284c7.svg)](LICENSE)

> Measures raw and gzipped asset sizes across build directories, posts a Markdown size table to Step Summary, and enforces byte budgets.

Part of the **[ElNeMeR Developer Ecosystem](https://tools.elnemer-ai.com/dev/)** — zero-dependency, fast startup (`<150ms`), zero third-party supply-chain bloat.

---

## Quick Start (GitHub Actions Workflow)

```yaml
name: Quality & Security Gate
on: [push, pull_request]

jobs:
  audit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: ElNeMeR Frontend & Binary Gzip Size Budget Guard
        uses: ElNeMeR70/elnemer-bundle-budget-action@v1
        with:
          dist-dir: 'dist'
          max-gzip-kb: '250'
```

## Local CLI Execution

```bash
python3 entrypoint.py
python3 -m unittest discover -s tests -v
```

## Interactive Browser Companion
Try 60+ instant offline developer utilities in your browser at **[https://tools.elnemer-ai.com/dev/](https://tools.elnemer-ai.com/dev/)**.

## License
MIT © [Eng. Mahmoud Bek ElNemer](https://elnemer-ai.com)
