# Implementation Plan: Edit Task Details UI

**Backlog ID**: BL-06 | **Branch**: `006-edit-task-ui` | **Date**: 2026-12-17  
**Spec**: [spec.md](./spec.md) | **Status**: Planned (implementation open)

## Summary

Enable the existing Jinja detail form and wire it with JavaScript to
`PUT /api/tasks/{id}`. Reuse members list and enums already in the app. No new
backend endpoints.

## Technical Context

**Language/Version**: Python 3.11+ / FastAPI / Jinja2 / vanilla JS  
**Depends on**: BL-05 retrieve/update API  
**Testing**: API already covered; add a light UI/JS smoke note or optional test

## Constitution Check

- [x] Reuse existing API (no new services)
- [x] Validate via existing Pydantic rules
- [x] Keep UI simple (no SPA framework)
- [x] No auth

## Project Structure

```text
app/templates/task_detail.html   # enable inputs; add form id
app/static/app.js                # submit handler for edit form
# optional: tests for PUT already in test_tasks_api.py
```

## Complexity Tracking

None — UI wiring only.
