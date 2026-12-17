# Research: Seed & Persist (BL-04)

## Decision: Count-based seed gate

Seed only when both TeamMember and Task counts are zero.

## Decision: Lifespan startup hook

Initialize DB/seed during FastAPI lifespan instead of deprecated on_event.
