---
description: "Implementation tasks for Team Task Tracker workshop demo"
---

# Tasks: Team Task Tracker

**Input**: Design documents from `/specs/001-team-task-tracker/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Included per constitution and plan.

**Organization**: Tasks grouped by user story. Completed items show workshop
progress; open items are intentional for live `/speckit-implement` and
`/speckit-converge` demos.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: US1–US5 mapping

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan (`app/`, `tests/`)
- [x] T002 Initialize Python project with FastAPI dependencies in `requirements.txt`
- [x] T003 [P] Configure `.gitignore` for `.venv/`, `data/`, `__pycache__/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure before user stories

- [x] T004 Setup SQLite session/engine helpers in `app/database/session.py`
- [x] T005 [P] Implement Task and TeamMember models in `app/models/task.py`
- [x] T006 [P] Implement Pydantic schemas in `app/schemas/task.py`
- [x] T007 Create task service layer skeleton in `app/services/tasks.py`
- [x] T008 Wire FastAPI app entrypoint and health route in `app/main.py`, `app/api/health.py`
- [x] T009 Implement first-run seed in `app/database/seed.py`

**Checkpoint**: Foundation ready

---

## Phase 3: User Story 1 - View Shared Work Board (Priority: P1) 🎯 MVP

**Goal**: Display tasks (or empty state) on a shared board.

**Independent Test**: Open `/` and see seeded tasks.

### Tests for User Story 1

- [x] T010 [P] [US1] API test for listing tasks in `tests/test_tasks_api.py`
- [ ] T011 [P] [US1] UI empty-state assertion helper (optional polish) in `tests/test_ui_board.py`

### Implementation for User Story 1

- [x] T012 [US1] Implement list endpoint `GET /api/tasks` in `app/api/tasks.py`
- [x] T013 [US1] Render board template in `app/templates/board.html`
- [x] T014 [US1] Add basic styles in `app/static/styles.css`
- [x] T015 [US1] Show empty state when no tasks match/exist

**Checkpoint**: Board visible with seed data

---

## Phase 4: User Story 2 - Create a Task (Priority: P1)

**Goal**: Create validated tasks from UI/API.

**Independent Test**: POST valid task; reject blank title.

### Tests for User Story 2

- [x] T016 [P] [US2] API tests for create + blank title validation in `tests/test_tasks_api.py`
- [x] T017 [P] [US2] API test rejecting unknown assignee

### Implementation for User Story 2

- [x] T018 [US2] Implement `POST /api/tasks` with validation in `app/api/tasks.py`
- [x] T019 [US2] Add create form on board UI in `app/templates/board.html`
- [x] T020 [US2] Wire create form JS in `app/static/app.js`
- [ ] T021 [US2] Improve inline field-level error presentation in UI

**Checkpoint**: Create path works via UI and API

---

## Phase 5: User Story 3 - View and Edit Task Details (Priority: P2)

**Goal**: Open a task and update fields/status.

**Independent Test**: Edit status/title and confirm persistence.

### Tests for User Story 3

- [x] T022 [P] [US3] API tests for get + update in `tests/test_tasks_api.py`
- [ ] T023 [P] [US3] API test for blank-title update rejection (extend coverage)

### Implementation for User Story 3

- [x] T024 [US3] Implement `GET /api/tasks/{id}` and `PUT /api/tasks/{id}`
- [ ] T025 [US3] Complete task detail/edit page UX in `app/templates/task_detail.html`
- [ ] T026 [US3] Wire edit form submit + status changes in `app/static/app.js`
- [ ] T027 [US3] Link board rows to detail view consistently

**Checkpoint**: Partial — API update exists; UI edit still open

---

## Phase 6: User Story 4 - Filter the Board (Priority: P2)

**Goal**: Combined filters with empty-state messaging.

**Independent Test**: Filter by status+priority; confirm AND semantics.

### Tests for User Story 4

- [x] T028 [P] [US4] API filter tests (single + combined) in `tests/test_tasks_api.py`
- [ ] T029 [P] [US4] UI filter interaction smoke test (optional)

### Implementation for User Story 4

- [x] T030 [US4] Support query params on `GET /api/tasks`
- [ ] T031 [US4] Finish filter controls + clear filters UX on board
- [ ] T032 [US4] Ensure filtered empty state copy differs from global empty state

**Checkpoint**: API filtering done; UI filter polish open

---

## Phase 7: User Story 5 - Persist and Seed on First Run (Priority: P1)

**Goal**: Seed once; persist across restarts.

### Tests for User Story 5

- [x] T033 [P] [US5] Seed-once test in `tests/test_seed.py`
- [x] T034 [P] [US5] Health endpoint test in `tests/test_health.py`

### Implementation for User Story 5

- [x] T035 [US5] Initialize DB and seed on startup
- [x] T036 [US5] Persist SQLite file under `data/` (gitignored)

---

## Phase 8: Polish & Cross-Cutting Concerns

- [ ] T037 [P] Expand README with facilitator demo script pointers
- [ ] T038 Run full quickstart validation and fix remaining gaps
- [ ] T039 `/speckit-analyze` findings addressed (see analysis notes below)
- [ ] T040 `/speckit-converge` after remaining implementation

---

## Dependencies & Execution Order

1. Setup → Foundational → US1/US2/US5 (mostly complete in this prepared repo)
2. Remaining open work concentrates on US3 UI edit + US4 filter UX + polish
3. After completing open tasks, run `/speckit-converge`

## Workshop Demo Focus

Show completed checkboxes for foundation + create/list, then invite participants
to continue with open tasks via:

```text
/speckit-implement
Continue only the unchecked tasks in tasks.md, starting with T025–T027 and T031–T032.
```
