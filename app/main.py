from contextlib import asynccontextmanager
from fastapi import FastAPI
from datetime import datetime
from sqlmodel import select, Session
from app.database import create_db_and_tables, engine
from app.models import Campaign
from app.routers import campaigns

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize DB and seed dummy data if empty
    create_db_and_tables()
    with Session(engine) as session:
        if not session.exec(select(Campaign)).first():
            session.add_all([
                Campaign(name="Summer Launch", due_date=datetime.now()),
                Campaign(name="Black Friday", due_date=datetime.now())
            ])
            session.commit()
    yield

app = FastAPI(
    title="Campaign Management API",
    description="A RESTful API built with FastAPI and SQLModel.",
    version="1.0.0",
    lifespan=lifespan,
    root_path="/api/v1"
)

# Include API Routers
app.include_router(campaigns.router)

@app.get("/", tags=["healthcheck"])
async def root():
    """Health check endpoint."""
    return {"message": "Hello World. Welcome to the Campaign API!"}
