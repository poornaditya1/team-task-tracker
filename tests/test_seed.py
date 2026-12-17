from sqlalchemy import func, select
from sqlalchemy.orm import sessionmaker

from app.database.seed import seed_if_empty
from app.database.session import Base, make_engine
from app.models.task import Task, TeamMember


def test_seed_runs_only_once(tmp_path):
    engine = make_engine(f"sqlite:///{tmp_path / 'seed.db'}")
    SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    assert seed_if_empty(db) is True
    members = db.scalar(select(func.count()).select_from(TeamMember))
    tasks = db.scalar(select(func.count()).select_from(Task))
    assert members == 4
    assert tasks == 4

    assert seed_if_empty(db) is False
    assert db.scalar(select(func.count()).select_from(Task)) == 4
    db.close()
