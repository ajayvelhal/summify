from sqlmodel import create_engine,Session

database_url = "sqlite:///./test.db"


engine = create_engine(database_url, echo=True)


def getSession():
    """
    Generator function that creates a new database session per request,
    yields it to the route controller, and guarantees it closes afterward.
    """
    with Session(engine) as session:
        yield session
