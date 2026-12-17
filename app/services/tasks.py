from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import Task, TeamMember
from app.schemas.task import Priority, Status, TaskCreate, TaskUpdate


class TaskService:
    def __init__(self, db: Session):
        self.db = db

    def list_members(self) -> list[TeamMember]:
        return list(self.db.scalars(select(TeamMember).order_by(TeamMember.name)).all())

    def list_tasks(
        self,
        status_filter: Status | None = None,
        assignee: str | None = None,
        priority: Priority | None = None,
    ) -> list[Task]:
        query = select(Task)
        if status_filter is not None:
            query = query.where(Task.status == status_filter.value)
        if assignee:
            query = query.where(Task.assignee == assignee)
        if priority is not None:
            query = query.where(Task.priority == priority.value)
        query = query.order_by(Task.id.asc())
        return list(self.db.scalars(query).all())

    def get_task(self, task_id: int) -> Task:
        task = self.db.get(Task, task_id)
        if task is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        return task

    def _ensure_assignee(self, assignee: str) -> None:
        exists = self.db.scalar(select(TeamMember).where(TeamMember.name == assignee))
        if exists is None:
            raise HTTPException(
                status_code=422,
                detail=f"Assignee '{assignee}' is not a predefined team member",
            )

    def create_task(self, payload: TaskCreate) -> Task:
        self._ensure_assignee(payload.assignee)
        task = Task(
            title=payload.title,
            description=payload.description,
            assignee=payload.assignee,
            priority=payload.priority.value,
            status=payload.status.value,
        )
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def update_task(self, task_id: int, payload: TaskUpdate) -> Task:
        task = self.get_task(task_id)
        self._ensure_assignee(payload.assignee)
        task.title = payload.title
        task.description = payload.description
        task.assignee = payload.assignee
        task.priority = payload.priority.value
        task.status = payload.status.value
        task.updated_at = datetime.now(timezone.utc)
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task
