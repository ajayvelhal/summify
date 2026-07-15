from sqlmodel import SQLModel,create_engine,Session

DB_USER = "postgres"
DB_PASSWORD = "Nupi.123"  # Leave blank if you didn't set a password during createuser
DB_HOST = "localhost"
DB_PORT = "5433"
DB_NAME = "summify_db"

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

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
