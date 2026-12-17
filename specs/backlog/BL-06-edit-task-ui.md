# BL-06 — Edit task details in the UI

| Field | Value |
|---|---|
| **ID** | BL-06 |
| **Status** | **in progress** |
| **Priority** | P2 |
| **Feature folder** | [`../006-edit-task-ui/`](../006-edit-task-ui/) |

## Story

As a team member, I open a task and edit title, description, assignee, priority,
and status through a working form so the board stays accurate without using
raw API calls.

## Scope

- Enable detail-page edit form
- Wire save to existing `PUT /api/tasks/{id}` (BL-05)
- Show validation errors in the UI
- Reflect updates after save (reload or in-place)

## Out of scope

- Delete
- Auth
- New API endpoints (reuse BL-05)

## Acceptance (summary)

- [ ] Form fields are editable (not disabled)
- [ ] Save persists changes via PUT
- [ ] Blank title shows a clear UI error
- [ ] Status can move to any allowed value

## Spec Kit progress (ongoing demo)

| Artifact | State |
|---|---|
| `spec.md` | done (clarified) |
| `plan.md` / research / data-model / contracts / checklist | done |
| `tasks.md` | generated — implementation tasks still open |
| Code / `/speckit-implement` | **not started** (form still disabled in app) |

## Next Spec Kit command for the team demo

```text
/speckit-implement
Implement unchecked tasks in specs/006-edit-task-ui/tasks.md.
Wire the detail form to PUT /api/tasks/{id}. Run pytest -q.
Do not start BL-07+.
```
