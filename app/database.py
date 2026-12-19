
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Location of the SQLite database
DATABASE_URL = "sqlite:///./tasks.db"

# Create the database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for our database models
Base = declarative_base()


# Function that provides a database session
def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
