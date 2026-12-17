# Data Model: Edit Task UI (BL-06)

No schema changes. Edits use existing Task fields:

| Field | Editable |
|---|---|
| title | yes (required, non-blank) |
| description | yes (optional) |
| assignee | yes (predefined members) |
| priority | yes (low/medium/high) |
| status | yes (todo/in_progress/in_review/done) |
| id / created_at / updated_at | read-only display |
