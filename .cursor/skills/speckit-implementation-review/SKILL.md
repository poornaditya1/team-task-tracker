---
name: speckit-implementation-review
description: Review completed or partially completed feature implementations against Spec Kit requirements, technical plans, tasks, and tests. Use before declaring a feature complete, during code review, or when checking implementation gaps.
---

# Spec Kit Implementation Review

## Purpose

Verify that the actual implementation satisfies the approved specification and technical design.

A feature is not complete simply because its implementation tasks appear finished.

## 1. Review Inputs

Inspect:

- `spec.md`
- `plan.md`
- `tasks.md`
- Relevant API contracts.
- Data models.
- Source code.
- Automated tests.
- Backlog story.
- `BACKLOG.md`

Confirm the active feature directory before reviewing.

## 2. Requirement Traceability

For each requirement:

1. Identify its acceptance criteria.
2. Locate the corresponding implementation.
3. Identify relevant tests.
4. Determine whether the behavior is implemented.
5. Record any missing or partially implemented behavior.

Do not infer that a requirement is complete merely because related source files exist.

## 3. Technical Design Review

Check whether implementation aligns with:

- Approved architecture.
- API contracts.
- Data models.
- Integration patterns.
- Security requirements.
- Error handling.
- Logging and observability.
- Performance expectations.
- Deployment assumptions.

If the design has changed intentionally, update the relevant technical artifacts.

Do not silently accept undocumented architectural changes.

## 4. Task Review

Review each task and determine whether it is:

- Complete and verified.
- In progress.
- Not started.
- Blocked.
- No longer applicable, with an explicit reason.

Preserve task identifiers.

Do not mark a task complete based only on an agent's claim.

## 5. Testing and Validation

Execute the relevant tests where possible.

Depending on the project, this may include:

- Unit tests.
- Integration tests.
- API tests.
- UI tests.
- Security checks.
- Build validation.
- Static analysis.
- Deployment validation.

Report the actual commands executed and their results.

If tests cannot be executed, state why.

Never fabricate successful test results.

## 6. Convergence

Run:

`/speckit-converge`

Review the generated results.

If convergence identifies additional tasks:

1. Inspect the reason for each task.
2. Confirm that the task is valid.
3. Implement the required work.
4. Run relevant tests.
5. Run convergence again.

Repeat until no material gaps remain.

## 7. Definition of Done

A feature can be considered complete when:

- All approved acceptance criteria are satisfied.
- Technical design is accurately documented.
- Required implementation tasks are complete.
- Relevant tests have been executed.
- Test results are acceptable.
- Convergence has been reviewed.
- No material gaps remain.
- Backlog and story status are synchronized.
- Known limitations are documented.

## 8. Review Output

Provide a concise review containing:

- Feature name and backlog ID.
- Requirements coverage.
- Implementation assessment.
- Technical design alignment.
- Task completion status.
- Tests executed and results.
- Convergence results.
- Outstanding gaps.
- Final recommendation: Complete, In Progress, or Blocked.

Only recommend Complete when the definition of done is satisfied.
