# Data Model: View Task Board (BL-02)

Reads existing `Task` entity:

| Field | Shown on board |
|---|---|
| title | yes |
| assignee | yes |
| priority | yes (`low`/`medium`/`high`) |
| status | yes (`todo`/`in_progress`/`in_review`/`done`) |
| description | detail page only |
| created_at / updated_at | detail page only |
