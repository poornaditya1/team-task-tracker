# Data Model: Project Foundation (BL-01)

No domain entities in this feature. Establishes SQLAlchemy `Base` and session
factory only so later backlog items can register models.

| Concern | Approach |
|---|---|
| Engine | SQLite URL from config |
| Session | `sessionmaker` + FastAPI dependency |
| Metadata | Declarative Base shared by later features |
