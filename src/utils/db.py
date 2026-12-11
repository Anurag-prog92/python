

# Import SQLAlchemy engine creator
from sqlalchemy import create_engine

# Import session factory and model base
from sqlalchemy.orm import sessionmaker, declarative_base

# Import our application settings
from src.utils.settings import settings


# Base class for all database models
Base = declarative_base()


# Create database engine
# Uses the PostgreSQL URL from .env
engine = create_engine(
    url=settings.DB_CONNECTION
)


# Create a database session factory
# Every session will use our engine
LocalSession = sessionmaker(
    bind=engine
)


# Function used by FastAPI to provide a database session
def get_db():

    # Create a new database session
    session = LocalSession()

    try:
        # Give the session to the API endpoint
        yield session

    finally:
        # Close the session after the request finishes
        session.close()