# Implementation Plan: View Task Board

**Backlog ID**: BL-02 | **Branch**: `002-view-task-board` | **Date**: 2026-12-17  
**Spec**: [spec.md](./spec.md) | **Status**: Completed

## Summary

Add task list API + Jinja board template with empty state and detail links.

## Technical Context

**Language/Version**: Python 3.11+ / FastAPI / Jinja2  
**Storage**: Reads Task rows via SQLAlchemy  
**Testing**: pytest API list coverage

## Constitution Check

- [x] Simple UI without SPA framework
- [x] Empty state required
- [x] Modular API vs templates

## Project Structure

```text
app/api/tasks.py          # GET /api/tasks
app/services/tasks.py     # list_tasks
app/templates/board.html
app/templates/task_detail.html  # read-only for now
app/static/styles.css
tests/test_tasks_api.py   # list cases
```
