# Implementation Plan: Seed Data & Persistence

**Backlog ID**: BL-04 | **Branch**: `004-seed-and-persist` | **Date**: 2026-12-17  
**Spec**: [spec.md](./spec.md) | **Status**: Completed

## Summary

Initialize SQLite on startup, create tables, and seed only when empty.

## Technical Context

**Storage**: `data/tasks.db` (gitignored)  
**ORM**: SQLAlchemy 2.x models for Task and TeamMember  
**Testing**: temporary DB path in pytest

## Constitution Check

- [x] SQLite local persistence
- [x] Seed-once behavior
- [x] DB files gitignored

## Project Structure

```text
app/models/task.py
app/database/session.py
app/database/seed.py
app/main.py                 # lifespan init + seed
tests/test_seed.py
```
