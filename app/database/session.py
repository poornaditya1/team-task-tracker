from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import DATA_DIR, DEFAULT_DATABASE_URL


class Base(DeclarativeBase):
    pass


def make_engine(database_url: str | None = None):
    url = database_url or DEFAULT_DATABASE_URL
    if url.startswith("sqlite:///"):
        DATA_DIR.mkdir(parents=True, exist_ok=True)
    connect_args = {"check_same_thread": False} if url.startswith("sqlite") else {}
    return create_engine(url, connect_args=connect_args)


engine = make_engine()
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db(database_url: str | None = None) -> None:
    """Create tables on the configured (or provided) engine."""
    target_engine = make_engine(database_url) if database_url else engine
    # Import models so metadata is populated.
    from app import models  # noqa: F401

    Base.metadata.create_all(bind=target_engine)
