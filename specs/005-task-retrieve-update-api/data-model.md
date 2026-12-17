# Data Model: Retrieve & Update API (BL-05)

No new tables. Updates mutate `Task` fields and refresh `updated_at`.

### Filter semantics (list)

| Query param | Behavior |
|---|---|
| status | optional exact match |
| assignee | optional exact match |
| priority | optional exact match |
| combination | AND across provided params |
