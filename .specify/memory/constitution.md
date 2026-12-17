# Team Task Tracker Constitution

## Core Principles

### I. Simplicity First
Keep the architecture simple and appropriate for a small internal application.
Prefer readable, maintainable, modular code over unnecessary abstractions.
Do not introduce frameworks, services, or layers that are not justified by an
in-scope requirement.

### II. Validated Boundaries
Validate all user input at the API boundary. Enforce business rules in the
application layer. Return clear, actionable validation errors. Never persist
invalid task state.

### III. Tested Behavior
Use automated tests for business logic and API behavior. Prefer focused unit
and API tests over brittle UI automation for this workshop. A task is not
complete until its relevant tests pass.

### IV. Local Persistence
Persist application data in SQLite for this workshop. Seed sample data only
when the database is first initialized. Keep secrets and local database files
out of source control.

### V. Scoped Delivery
Do not add authentication, external integrations, cloud dependencies,
notifications, attachments, multi-tenancy, or real-time collaboration in the
first release. Optimize for a clear, easy-to-use workflow.

### VI. Accessible Interface
Provide accessible, responsive user interfaces with clear loading, error, and
empty states. Prefer progressive enhancement with lightweight HTML/CSS/JS.

### VII. Documented Execution
Document setup, execution, and testing instructions. Avoid introducing
dependencies unless they solve a clear requirement.

## Technology Guardrails

- Backend: Python 3.11+ with FastAPI and Pydantic
- Persistence: SQLite via SQLAlchemy 2.x (or equally simple approach)
- Frontend: server-rendered templates or minimal HTML/CSS/JavaScript
- Testing: pytest with FastAPI TestClient
- Runtime: one application process, one local SQLite database

## Development Workflow

1. Establish or update the constitution before feature work.
2. Specify behavior in business language before choosing implementation details.
3. Clarify ambiguity before planning.
4. Plan architecture, data model, contracts, and validation approach.
5. Break work into dependency-ordered tasks.
6. Analyze artifacts for consistency before implementation.
7. Implement and test in task order.
8. Converge implementation against the approved artifacts.

## Governance

This constitution supersedes informal coding preferences for this workshop.
Amendments must be documented in this file with a version bump.
Generated plans, tasks, and code must be reviewed against these principles
before acceptance.

**Version**: 1.0.0 | **Ratified**: 2026-12-17 | **Last Amended**: 2026-12-17
