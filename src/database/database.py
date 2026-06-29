from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from src.core.config import settings

# In SQLite, the connection URL should be like sqlite:///./test.db
# connect_args={"check_same_thread": False} is needed for SQLite to avoid thread-related errors
engine = create_engine(
    settings.DATABASE_URL, 
    connect_args={"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """
    Dependency function to yield a database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
