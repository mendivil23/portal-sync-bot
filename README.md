![Project preview](assets/preview.svg)

# Portal Sync Bot

[![tests](https://github.com/mendivil23/portal-sync-bot/actions/workflows/tests.yml/badge.svg)](https://github.com/mendivil23/portal-sync-bot/actions/workflows/tests.yml)
[![python](https://img.shields.io/badge/python-3.11%2B-2563EB.svg)](https://www.python.org/)
[![license](https://img.shields.io/badge/license-MIT-0F766E.svg)](LICENSE)

Python automation scaffold for authenticated portal extraction and Google Sheets synchronization.

## Business context

Many operations teams still depend on internal web portals that have no export API or only partial reporting features. This project shows how to structure a Selenium-style automation workflow that logs in, extracts records, normalizes them, and pushes them into a usable spreadsheet format.

## What it demonstrates

- authenticated automation architecture
- Selenium-oriented client abstraction
- normalization and deduplication logic
- spreadsheet sync layer
- testable transformation code

## Example use case

Sync shift request or attendance records from an internal workforce portal into a shared operations spreadsheet for managers.

## Architecture

```mermaid
flowchart LR
    A[Authenticated portal] --> B[PortalAutomationClient]
    B --> C[Collected records]
    C --> D[Normalize statuses]
    D --> E[Deduplicate rows]
    E --> F[SheetWriter]
    F --> G[Operations spreadsheet]
```

## Example sync result

```json
{
  "rows_received": 3,
  "rows_written": 2
}
```

## Project structure

```text
src/portal_sync_bot/
  models.py
  selenium_client.py
  sheets.py
  sync_service.py
  transformers.py
tests/
  test_transformers.py
docs/
  case-study.md
```

## Local run idea

```bash
pip install -e .
python -m portal_sync_bot.sync_service
```

## Run tests

```bash
PYTHONPATH=src python -m unittest discover -s tests
```

## Case study

See [docs/case-study.md](docs/case-study.md) for the business framing and the delivery assumptions behind the repo structure.
