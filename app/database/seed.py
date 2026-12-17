from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.task import Task, TeamMember

SEED_MEMBERS = [
    "Alex Rivera",
    "Jordan Lee",
    "Sam Patel",
    "Casey Nguyen",
]

SEED_TASKS = [
    {
        "title": "Draft sprint goals",
        "description": "Capture top outcomes for the next two weeks.",
        "assignee": "Alex Rivera",
        "priority": "high",
        "status": "todo",
    },
    {
        "title": "Review API contract",
        "description": "Walk through OpenAPI with the team.",
        "assignee": "Jordan Lee",
        "priority": "medium",
        "status": "in_progress",
    },
    {
        "title": "Prepare demo script",
        "description": "Facilitator notes for Spec Kit workshop.",
        "assignee": "Sam Patel",
        "priority": "high",
        "status": "in_review",
    },
    {
        "title": "Polish empty states",
        "description": "Ensure empty filter and empty board copy differ.",
        "assignee": "Casey Nguyen",
        "priority": "low",
        "status": "todo",
    },
]


def seed_if_empty(db: Session) -> bool:
    """Insert sample data only when members/tasks tables are empty.

    Returns True when seed data was inserted.
    """
    member_count = db.scalar(select(func.count()).select_from(TeamMember)) or 0
    task_count = db.scalar(select(func.count()).select_from(Task)) or 0
    if member_count > 0 or task_count > 0:
        return False

    for name in SEED_MEMBERS:
        db.add(TeamMember(name=name))
    for payload in SEED_TASKS:
        db.add(Task(**payload))
    db.commit()
    return True
