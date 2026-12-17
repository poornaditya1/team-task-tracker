# Quickstart: Seed & Persist (BL-04)

```bash
rm -rf data/tasks.db    # optional: force fresh seed
uvicorn app.main:app --reload --port 8000
# restart once; confirm task count unchanged and no duplicates
pytest tests/test_seed.py -q
```
