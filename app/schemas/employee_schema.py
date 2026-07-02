from pydantic import BaseModel, Field
from datetime import date
from decimal import Decimal
from typing import Optional


# ----------------------------
# Create Employee
# ----------------------------
class EmployeeCreate(BaseModel):
    employee_code: str = Field(..., min_length=3, max_length=20)
    phone: str = Field(..., min_length=10, max_length=15)
    address: str
    salary: Decimal
    joining_date: date
    user_id: int
    department_id: int


# ----------------------------
# Update Employee
# ----------------------------
class EmployeeUpdate(BaseModel):
    employee_code: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    salary: Optional[Decimal] = None
    joining_date: Optional[date] = None
    department_id: Optional[int] = None


# ----------------------------
# Employee Response
# ----------------------------
class EmployeeResponse(BaseModel):
    id: int
    employee_code: str
    phone: str
    address: str
    salary: Decimal
    joining_date: date
    user_id: int
    department_id: int

    class Config:
        from_attributes = True

from typing import List

class EmployeePaginationResponse(BaseModel):
    total_records: int
    page: int
    limit: int
    employees: List[EmployeeResponse]