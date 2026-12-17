from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.api import health, tasks
from app.database.seed import seed_if_empty
from app.database.session import SessionLocal, get_db, init_db
from app.schemas.task import Priority, Status
from app.services.tasks import TaskService

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    db = SessionLocal()
    try:
        seed_if_empty(db)
    finally:
        db.close()
    yield


app = FastAPI(title="Team Task Tracker", version="0.1.0", lifespan=lifespan)
app.include_router(health.router)
app.include_router(tasks.router)
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


STATUS_LABELS = {
    "todo": "To Do",
    "in_progress": "In Progress",
    "in_review": "In Review",
    "done": "Done",
}

PRIORITY_LABELS = {
    "low": "Low",
    "medium": "Medium",
    "high": "High",
}


@app.get("/", response_class=HTMLResponse)
def board(
    request: Request,
    status: Status | None = None,
    assignee: str | None = None,
    priority: Priority | None = None,
    db: Session = Depends(get_db),
) -> HTMLResponse:
    service = TaskService(db)
    task_list = service.list_tasks(status_filter=status, assignee=assignee, priority=priority)
    members = service.list_members()
    filters_active = any([status, assignee, priority])
    return templates.TemplateResponse(
        request,
        "board.html",
        {
            "tasks": task_list,
            "members": members,
            "status_labels": STATUS_LABELS,
            "priority_labels": PRIORITY_LABELS,
            "filters": {
                "status": status.value if status else "",
                "assignee": assignee or "",
                "priority": priority.value if priority else "",
            },
            "filters_active": filters_active,
            # Workshop note: filter UI and edit UX are intentionally incomplete.
            "workshop_open_items": [
                "BL-06 Edit task UI (in progress — run /speckit-implement)",
                "BL-07 Filter board UI (open)",
                "BL-08 Distinct empty states (open)",
                "BL-09 Search · BL-10 CSV export (open)",
            ],
        },
    )


@app.get("/tasks/{task_id}", response_class=HTMLResponse)
def task_detail(
    request: Request,
    task_id: int,
    db: Session = Depends(get_db),
) -> HTMLResponse:
    service = TaskService(db)
    task = service.get_task(task_id)
    members = service.list_members()
    return templates.TemplateResponse(
        request,
        "task_detail.html",
        {
            "task": task,
            "members": members,
            "status_labels": STATUS_LABELS,
            "priority_labels": PRIORITY_LABELS,
            # Placeholder page — edit wiring left open for workshop.
            "edit_ready": False,
        },
    )
