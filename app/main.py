from fastapi import FastAPI

from app.database.database import engine
from app.database import models

# Create all database tables
models.Base.metadata.create_all(bind=engine)

# Initialize FastAPI application
app = FastAPI(
    title="Smart Employee Management System API",
    description="Employee Management System with Authentication and Role-Based Access Control",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Employee Management System API"
    }