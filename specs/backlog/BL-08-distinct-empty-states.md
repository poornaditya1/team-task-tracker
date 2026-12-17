# BL-08 — Distinct empty states

| Field | Value |
|---|---|
| **ID** | BL-08 |
| **Status** | open |
| **Priority** | P2 |
| **Feature folder** | — (not started) |

## Story

As a team member, when there are no tasks at all vs when filters match nothing,
I see different messages and actions so I know what to do next.

## Scope

- Global empty state → prompt to create first task
- Filtered empty state → prompt to clear filters
- Distinct copy (and optional CTA)

## Out of scope

- New filter dimensions
- Search (BL-09)

## Acceptance (summary)

- [ ] No-tasks empty state differs from no-matches empty state
- [ ] Each state offers a sensible next action

## How to start (Spec Kit)

```text
/speckit-specify
Start backlog item BL-08 from specs/backlog/BL-08-distinct-empty-states.md.
Describe user needs and acceptance criteria only (no tech stack).
```
