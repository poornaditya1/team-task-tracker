---
name: speckit-feature-lifecycle
description: Manage the complete Spec Kit lifecycle for new, existing, and revised backlog features. Use when starting a feature, deciding the next Spec Kit command, creating specifications, planning, generating tasks, implementing, or completing a feature.
---

# Spec Kit Feature Lifecycle

## Purpose

Manage the complete lifecycle of a feature using the repository's native Spec Kit workflow.

The objective is to ensure that every feature moves through requirements, technical planning, tasks, implementation, validation, and convergence without losing traceability.

## 1. Understand the Repository

Before taking action:

1. Read the root `AGENTS.md`.
2. Read `SPEC_KIT_GUIDE.md`.
3. Inspect `BACKLOG.md`.
4. Identify the relevant individual backlog story.
5. Inspect `.specify/feature.json`.
6. Check `SPECIFY_FEATURE_DIRECTORY`, if configured.
7. Confirm the active feature directory.

Do not assume the Git branch identifies the active feature.

## 2. Determine the Feature Scenario

Classify the request into one of these scenarios:

### Scenario A: New feature

The feature does not exist in the backlog or feature documentation.

Actions:

1. Establish a unique backlog ID.
2. Create or update the individual backlog story.
3. Update `BACKLOG.md`.
4. Create the feature specification using `/speckit-specify`.
5. Continue through the standard workflow.

### Scenario B: Existing in-progress feature

The feature already has a specification and implementation tasks.

Actions:

1. Inspect the current feature artifacts.
2. Identify completed and incomplete tasks.
3. Review the actual implementation state.
4. Continue from the next incomplete task.
5. Do not recreate existing artifacts unnecessarily.

### Scenario C: Change to a completed feature

The user requests a change to a previously completed feature.

Actions:

1. Locate the existing feature.
2. Determine whether the change affects requirements or technical design.
3. Update the appropriate artifacts.
4. Generate or revise tasks.
5. Implement and validate the change.
6. Run convergence.
7. Update backlog status.

Do not create a duplicate feature for work that belongs to an existing feature.

## 3. Standard Workflow

Use the following sequence where applicable:

1. `/speckit-specify`
2. `/speckit-clarify`
3. `/speckit-plan`
4. `/speckit-checklist`
5. `/speckit-tasks`
6. `/speckit-analyze`
7. `/speckit-implement`
8. `/speckit-converge`

The constitution is project-wide. Use `/speckit-constitution` only when project-wide principles need to be created or revised.

Not every feature requires every optional quality gate. Use judgment and follow repository requirements.

## 4. Command Execution Rules

- Use the native Spec Kit commands installed in Cursor.
- Execute one command per Agent turn.
- Inspect all generated or modified files after each command.
- Resolve command output issues before continuing.
- Do not simulate a native command by independently creating its output.
- Do not proceed when the active feature directory is uncertain.

## 5. Implementation and Convergence Loop

After implementation:

1. Run `/speckit-converge`.
2. Review all identified gaps.
3. Inspect newly appended tasks.
4. Implement outstanding tasks.
5. Run relevant tests.
6. Run `/speckit-converge` again.

Repeat until no material gaps remain.

Convergence is a review and task-discovery mechanism. It does not automatically fix implementation gaps.

## 6. Backlog Synchronization

Keep both files synchronized:

- `BACKLOG.md`
- `backlog/BL-XX-*.md`

Update status when work begins, when it is blocked, and when it is completed.

Only mark a feature complete after implementation, tests, convergence, and required documentation updates have been reviewed.

## 7. Final Response

Summarize:

- Backlog ID.
- Feature name.
- Active feature directory.
- Current lifecycle stage.
- Artifacts created or updated.
- Implementation status.
- Tests executed.
- Convergence results.
- Remaining work or decisions.

Clearly distinguish verified completion from outstanding work.
