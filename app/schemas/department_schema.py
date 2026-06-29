from pydantic import BaseModel, Field
from typing import Optional


# ----------------------------
# Create Department
# ----------------------------
class DepartmentCreate(BaseModel):
    department_name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None


# ----------------------------
# Update Department
# ----------------------------
class DepartmentUpdate(BaseModel):
    department_name: Optional[str] = Field(None, min_length=2, max_length=100)
    description: Optional[str] = None


# ----------------------------
# Department Response
# ----------------------------
class DepartmentResponse(BaseModel):
    id: int
    department_name: str
    description: Optional[str]

    class Config:
        from_attributes = True