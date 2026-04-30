# Portal Sync Bot

Python automation scaffold for authenticated portal extraction and Google Sheets synchronization.

## Why this project exists

Many operations teams still depend on internal web portals that have no export API or only partial reporting features. This project shows how to structure a Selenium-style automation workflow that logs in, extracts records, normalizes them, and pushes them into a usable spreadsheet format.

## What it demonstrates

- authenticated automation architecture
- Selenium-oriented client abstraction
- normalization and deduplication logic
- spreadsheet sync layer
- testable transformation code

## Example use case

Sync shift request or attendance records from an internal workforce portal into a shared operations spreadsheet for managers.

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
```

## Local run idea

```bash
pip install -e .
python -m portal_sync_bot.sync_service
```

## Why this is a strong portfolio piece

Clients hiring for Selenium work usually want more than "I can click buttons." They want confidence around:

- login flows
- extraction accuracy
- deduplication
- output formatting
- maintainability

This repo is framed around that expectation.
