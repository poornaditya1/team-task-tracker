---
name: speckit-change-control
description: Keep Spec Kit artifacts synchronized when requirements, technical design, implementation scope, or discovered behavior changes during development. Use whenever a feature changes after specification or implementation has started.
---

# Spec Kit Change Control

## Purpose

Manage changes to a feature without allowing requirements, design, tasks, and implementation to drift apart.

The central rule is:

**Update the artifact that owns the changed decision.**

Do not update every document for every code change.

## 1. Inspect Before Changing

Before making changes:

1. Read the feature's `spec.md`.
2. Read `plan.md`.
3. Read `tasks.md`.
4. Inspect relevant design artifacts.
5. Inspect the affected source code and tests.
6. Identify the actual reason for the change.

Determine whether the change is functional, technical, implementation-related, or project-wide.

## 2. Classify the Change

### Type A: Functional requirement change

Examples:

- New capability.
- Modified business rule.
- Changed user workflow.
- New acceptance criterion.
- Changed authorization behavior.

Required action:

1. Update `spec.md` using `/speckit-specify`.
2. Clarify ambiguity using `/speckit-clarify` when needed.
3. Update `plan.md` if architecture changes.
4. Update relevant design artifacts.
5. Update `tasks.md`.
6. Run `/speckit-analyze`.
7. Implement the change.
8. Run `/speckit-converge`.

### Type B: Technical design change

Examples:

- API architecture change.
- Database schema change.
- Integration technology change.
- Authentication mechanism change.
- Infrastructure design change.

Required action:

1. Update `plan.md`.
2. Update relevant contracts and design artifacts.
3. Update `tasks.md`.
4. Run `/speckit-analyze`.
5. Implement the change.
6. Run tests.
7. Run `/speckit-converge`.

Do not change `spec.md` when the functional behavior remains the same.

### Type C: Implementation defect

Examples:

- A feature does not satisfy an acceptance criterion.
- A test reveals incorrect behavior.
- An implementation is incomplete.
- An edge case was not handled.

Required action:

1. Preserve the approved requirement.
2. Fix the implementation.
3. Add or update tests.
4. Add tasks if additional work is needed.
5. Run convergence.

Never rewrite the specification simply to make incorrect implementation appear correct.

### Type D: Newly discovered scope

Examples:

- An additional dependency is required.
- A missing integration is identified.
- An additional workflow is necessary.
- A previously unknown technical constraint is discovered.

Required action:

1. Determine whether it changes functional requirements.
2. Update `spec.md` if the user-visible scope changes.
3. Update `plan.md` if the technical approach changes.
4. Add tasks.
5. Analyze and implement.
6. Run convergence.

### Type E: Project-wide principle

Examples:

- New security standard.
- New coding convention.
- New architectural constraint.

Required action:

1. Review whether the change genuinely applies across the repository.
2. Update `constitution.md` using `/speckit-constitution`.
3. Assess whether existing feature plans are affected.
4. Update affected feature artifacts and tasks.

Do not put isolated feature decisions into the constitution.

## 3. Changes During Implementation

Check documentation alignment whenever a meaningful decision changes.

Examples:

- A new API is introduced.
- A database relationship changes.
- A user workflow is modified.
- An integration dependency is added.
- An acceptance criterion changes.

Routine code refactoring that does not change behavior or design decisions does not require rewriting the specification.

## 4. Preserve Traceability

- Preserve existing task identifiers.
- Do not silently delete approved requirements.
- Do not remove tasks simply to make progress appear complete.
- Add tasks when new work is discovered.
- Maintain links between requirements, design decisions, tasks, and tests.
- Record assumptions and unresolved decisions.

## 5. Final Change Report

Report:

- Change classification.
- Reason for the change.
- Artifacts updated.
- Implementation files changed.
- Tests executed.
- Convergence outcome.
- Remaining risks or decisions.
