from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config.settings import settings

# Create the SQLAlchemy engine using the DATABASE_URL from .env
engine = create_engine(settings.DATABASE_URL)

# Each request gets its own database session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# All models will inherit from this Base class
Base = declarative_base()


def get_db():
    """
    Dependency function for FastAPI routes.
    Yields a database session and closes it after the request is done.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
