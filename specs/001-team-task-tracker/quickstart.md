# Quickstart: Team Task Tracker

## Prerequisites

- Python 3.11+
- `pip` (or `uv`)
- Spec Kit skills available in Cursor (`.cursor/skills/`)

## Setup

```bash
cd team-task-tracker
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the app

```bash
uvicorn app.main:app --reload --port 8000
```

Open:
- UI: http://127.0.0.1:8000/
- API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/api/health

## Run tests

```bash
pytest -q
```

## Workshop note

This repository is intentionally mid-implementation:
- Listing, creating, seeding, and basic UI work.
- Edit detail polish, combined filter UX, and some tests remain open in `tasks.md`.

Use `/speckit-implement` to continue remaining tasks, then `/speckit-converge`.
