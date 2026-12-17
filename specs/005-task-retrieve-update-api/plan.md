# Implementation Plan: Retrieve & Update Task API

**Backlog ID**: BL-05 | **Branch**: `005-task-retrieve-update-api` | **Date**: 2026-12-17  
**Spec**: [spec.md](./spec.md) | **Status**: Completed

## Summary

Complete task read/update service methods and REST endpoints; add list filters;
leave HTML edit controls disabled for the workshop half-built demo.

## Technical Context

**API**: REST JSON  
**Validation**: Pydantic TaskUpdate + service assignee checks  
**Testing**: pytest get/update/filter cases

## Constitution Check

- [x] API boundary validation
- [x] No auth added
- [x] UI complexity deferred to later backlog items

## Project Structure

```text
app/schemas/task.py       # TaskUpdate, enums
app/services/tasks.py     # get_task, update_task, filtered list
app/api/tasks.py          # GET/PUT by id + query filters
app/templates/task_detail.html  # read-only / disabled form
tests/test_tasks_api.py
```
