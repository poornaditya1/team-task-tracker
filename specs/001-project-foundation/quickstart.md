# Quickstart: Project Foundation (BL-01)

```bash
source .venv/bin/activate
uvicorn app.main:app --reload --port 8000
curl http://127.0.0.1:8000/api/health
pytest tests/test_health.py -q
```
