---
name: backlog-sync
description: Maintain consistency between BACKLOG.md and individual backlog story files. Use when creating a backlog item, changing priority or status, starting a feature, completing a feature, or updating feature scope.
---

# Backlog Synchronization

## Purpose

Maintain a reliable overview of planned, in-progress, blocked, and completed work.

The repository has two backlog levels:

1. `BACKLOG.md` for the consolidated overview.
2. `backlog/` for individual story documentation.

Both must remain synchronized.

## 1. Before Updating

Inspect:

- `BACKLOG.md`
- Relevant files under `backlog/`
- Existing backlog ID conventions.
- Existing status and priority conventions.

Do not introduce new status labels without checking repository conventions.

## 2. Creating a Backlog Item

When creating a new item:

1. Identify the next valid unique backlog ID.
2. Create one individual Markdown story.
3. Include the business problem.
4. Describe the objective and expected capabilities.
5. Define scope and exclusions.
6. Include acceptance criteria.
7. Record known dependencies.
8. Assign priority and initial status.
9. Add the item to `BACKLOG.md`.

Do not reuse existing backlog IDs.

## 3. Updating a Backlog Item

When a feature changes:

1. Update its individual story.
2. Update the corresponding overview entry.
3. Preserve its ID.
4. Preserve relevant history and decisions.
5. Keep status and priority consistent.

Do not create duplicate story files for the same backlog item.

## 4. Status Management

Use the repository's established status labels.

Typical lifecycle:

    Planned
       ↓
    In Progress
       ↓
    Completed

Where needed, use the existing repository convention for blocked or deferred work.

A feature should move to In Progress when implementation begins.

A feature should move to Completed only after:

- Requirements are satisfied.
- Implementation is complete.
- Relevant tests are executed.
- Convergence is reviewed.
- No material gaps remain.
- Required documentation is updated.

## 5. Scope Changes

When the feature scope changes:

- Update the individual story.
- Update `BACKLOG.md` if the summary or scope changes.
- Coordinate with the Spec Kit change-control workflow.
- Ensure the feature specification and plan reflect approved changes.

The backlog is not a replacement for the detailed feature specification.

## 6. Final Validation

Before finishing:

- Confirm the backlog ID is unique.
- Confirm the story file exists.
- Confirm `BACKLOG.md` references the correct story.
- Confirm status values match.
- Confirm the summary reflects the actual implementation state.

## 7. Final Response

Report:

- Backlog ID.
- Story file created or updated.
- Overview entry updated.
- Status before and after.
- Any outstanding scope or status questions.
