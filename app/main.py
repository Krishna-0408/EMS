from fastapi import FastAPI

from app.database.database import engine
from app.database import models
from app.routers import auth,department,employee,profile


models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Employee Management System API"
)

# Register Router
app.include_router(auth.router)


app.include_router(department.router)

app.include_router(employee.router)

app.include_router(profile.router)
@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Employee Management System API"
    }