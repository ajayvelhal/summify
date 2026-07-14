from fastapi import FastAPI
from app.api.enpoints import router
from sqlmodel import SQLModel
from contextlib import contextmanager
from app.db.database import engine
from app.db.models import User, APIKey, SummaryCache
from contextlib import asynccontextmanager
from dotenv import load_dotenv
import os
load_dotenv()
print("DEBUG SYSTEM KEY CHECK:", os.environ.get("GEMINI_API_KEY"))

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create the database tables if they don't exist
    SQLModel.metadata.create_all(engine)
    yield
    # Perform any cleanup tasks here if needed

# FIX 2: Initialize FastAPI ONCE, combining the instance with the lifespan setup
app = FastAPI(title="SummifyAPI", lifespan=lifespan)

# Now attach the router to the correctly initialized app instance
app.include_router(router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"status": "online", "message": "SummifyAPI is live"}
