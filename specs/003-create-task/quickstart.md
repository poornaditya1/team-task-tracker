# Quickstart: Create Task (BL-03)

```bash
curl -X POST http://127.0.0.1:8000/api/tasks \
  -H 'Content-Type: application/json' \
  -d '{"title":"Demo task","description":"","assignee":"Alex Rivera","priority":"medium","status":"todo"}'
pytest tests/test_tasks_api.py -k create -q
```
