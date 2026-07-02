from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import User

from app.dependencies.auth import (
    get_current_admin,
    get_current_user
)

from app.schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from app.services.employee_service import (
    create_employee,
    get_all_employees,
    get_employee,
    update_employee,
    delete_employee
)

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.post("/", status_code=status.HTTP_201_CREATED)
def add_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    result = create_employee(employee, db)

    if not result["status"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["message"]
        )

    return result


from typing import Optional

from typing import Optional
from app.schemas.employee_schema import EmployeePaginationResponse


@router.get("/", response_model=EmployeePaginationResponse)
def all_employees(

    search: Optional[str] = None,

    page: int = 1,

    limit: int = 10,

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user)

):

    return get_all_employees(
        db=db,
        search=search,
        page=page,
        limit=limit
    )

@router.get("/{employee_id}", response_model=EmployeeResponse)
def employee_by_id(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    employee = get_employee(employee_id, db)

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return employee


@router.put("/{employee_id}", response_model=EmployeeResponse)
def edit_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    updated_employee = update_employee(
        employee_id,
        employee,
        db
    )

    if updated_employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return updated_employee


@router.delete("/{employee_id}")
def remove_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    deleted = delete_employee(employee_id, db)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return {
        "message": "Employee deleted successfully."
    }