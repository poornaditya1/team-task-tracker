# Implementation Plan: Create Task

**Backlog ID**: BL-03 | **Branch**: `003-create-task` | **Date**: 2026-12-17  
**Spec**: [spec.md](./spec.md) | **Status**: Completed

## Summary

Add Pydantic create schema, service create method, POST endpoint, and board form JS.

## Technical Context

**Primary Dependencies**: FastAPI, Pydantic validators  
**Testing**: pytest create + validation cases

## Constitution Check

- [x] Validate at API boundary
- [x] Business rule for assignee membership
- [x] Automated tests for create path

## Project Structure

```text
app/schemas/task.py       # TaskCreate
app/services/tasks.py     # create_task
app/api/tasks.py          # POST /api/tasks
app/templates/board.html  # create form
app/static/app.js         # submit handler
tests/test_tasks_api.py
```
