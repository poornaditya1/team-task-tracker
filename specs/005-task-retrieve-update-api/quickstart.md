# Quickstart: Retrieve & Update API (BL-05)

```bash
curl http://127.0.0.1:8000/api/tasks/1
curl -X PUT http://127.0.0.1:8000/api/tasks/1 \
  -H 'Content-Type: application/json' \
  -d '{"title":"Draft sprint goals","description":"Updated","assignee":"Alex Rivera","priority":"high","status":"in_progress"}'
curl 'http://127.0.0.1:8000/api/tasks?status=todo&priority=high'
pytest tests/test_tasks_api.py -q
```
