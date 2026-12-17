# Research: Edit Task UI (BL-06)

## Decision: Client-side PUT from detail page

Keep server-rendered page; use `fetch` on Save (same pattern as create form).

## Decision: No new endpoints

BL-05 already exposes GET/PUT. This feature is presentation + wiring only.

## Open for implement

Exact error-message formatting in the UI (string vs Pydantic detail array).
