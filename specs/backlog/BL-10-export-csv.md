# BL-10 — Export tasks to CSV

| Field | Value |
|---|---|
| **ID** | BL-10 |
| **Status** | open |
| **Priority** | P3 |
| **Feature folder** | — (not started) |

## Story

As a team member, I download the current (optionally filtered) task list as a
CSV file for offline sharing.

## Scope

- Export button on board
- CSV includes core task fields
- Respects active filters/search when present
- Local download only

## Out of scope

- Cloud storage upload
- Excel-specific formats
- Email delivery

## Acceptance (summary)

- [ ] CSV downloads successfully
- [ ] Columns include id, title, assignee, priority, status, timestamps
- [ ] Filtered export matches on-screen set

## How to start (Spec Kit)

```text
/speckit-specify
Start backlog item BL-10 from specs/backlog/BL-10-export-csv.md.
Describe user needs and acceptance criteria only (no tech stack).
```
