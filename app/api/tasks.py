from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.task import Priority, Status, TaskCreate, TaskRead, TaskUpdate, TeamMemberRead
from app.services.tasks import TaskService

router = APIRouter(prefix="/api", tags=["tasks"])


def get_service(db: Session = Depends(get_db)) -> TaskService:
    return TaskService(db)


@router.get("/members", response_model=list[TeamMemberRead])
def list_members(service: TaskService = Depends(get_service)) -> list[TeamMemberRead]:
    return service.list_members()


@router.get("/tasks", response_model=list[TaskRead])
def list_tasks(
    status_filter: Status | None = Query(default=None, alias="status"),
    assignee: str | None = None,
    priority: Priority | None = None,
    service: TaskService = Depends(get_service),
) -> list[TaskRead]:
    return service.list_tasks(status_filter=status_filter, assignee=assignee, priority=priority)


@router.post("/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    payload: TaskCreate,
    service: TaskService = Depends(get_service),
) -> TaskRead:
    return service.create_task(payload)


@router.get("/tasks/{task_id}", response_model=TaskRead)
def get_task(task_id: int, service: TaskService = Depends(get_service)) -> TaskRead:
    return service.get_task(task_id)


@router.put("/tasks/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    service: TaskService = Depends(get_service),
) -> TaskRead:
    return service.update_task(task_id, payload)
