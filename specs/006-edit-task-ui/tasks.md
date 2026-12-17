# Tasks: Edit Task Details UI (BL-06)

**Status**: In progress — planning complete, implementation open  
**Input**: plan.md, spec.md  
**Backlog story**: [`../backlog/BL-06-edit-task-ui.md`](../backlog/BL-06-edit-task-ui.md)

## Phase 1: Spec / plan (done for workshop)

- [x] T001 Write clarified `spec.md` for BL-06
- [x] T002 Write `plan.md`, research, data-model, contracts, checklist
- [x] T003 Generate this `tasks.md`

## Phase 2: Implementation (open — demo `/speckit-implement` here)

- [ ] T004 [US1] Enable inputs/selects on `app/templates/task_detail.html` (remove disabled)
- [ ] T005 [US1] Add edit form element ids and visible error region
- [ ] T006 [US1] Wire Save handler in `app/static/app.js` to `PUT /api/tasks/{id}`
- [ ] T007 [US1] On success, reload detail page or update displayed values
- [ ] T008 [US1] Surface validation errors (blank title) in the UI
- [ ] T009 [US2] Ensure status select includes all four statuses
- [ ] T010 [US3] Keep board link as cancel/navigate-away path (no autosave)
- [ ] T011 Set `edit_ready` / workshop banner copy so BL-06 no longer shows as blocked
- [ ] T012 Run `pytest -q` and smoke-test edit in browser

## Phase 3: Closeout (open)

- [ ] T013 `/speckit-converge` against this feature
- [ ] T014 Mark `specs/backlog/BL-06-edit-task-ui.md` and `specs/BACKLOG.md` as done

---

## Workshop note

Stop before Phase 2 when facilitating. Ask the team to run:

```text
/speckit-implement
Implement only unchecked tasks in specs/006-edit-task-ui/tasks.md.
```
