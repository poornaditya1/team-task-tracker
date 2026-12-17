# Quickstart: Edit Task UI (BL-06)

**Current workshop state:** form is still disabled until `/speckit-implement`.

After implementation:

```bash
uvicorn app.main:app --reload --port 8000
open http://127.0.0.1:8000/tasks/1
# edit fields → Save → refresh → confirm persistence
pytest -q
```
