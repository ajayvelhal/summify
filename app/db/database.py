import os
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv
from sqlmodel import SQLModel,create_engine,Session

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

DB_USER = os.environ["DB_USER"]
DB_PASSWORD = quote_plus(os.environ["DB_PASSWORD"])
DB_HOST = os.environ["DB_HOST"]
DB_PORT = os.environ["DB_PORT"]
DB_NAME = os.environ["DB_NAME"]
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
print(f"DEBUG DATABASE_URL: {DATABASE_URL}")  # Debugging line to check the constructed DATABASE_URL
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
def getSession():
    """
    Generator function that creates a new database session per request,
    yields it to the route controller, and guarantees it closes afterward.
    """
    with Session(engine) as session:
        yield session
