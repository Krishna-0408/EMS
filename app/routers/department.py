from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import User
from app.dependencies.auth import (
    get_current_admin,
    get_current_user
)

from app.schemas.department_schema import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse
)

from app.services.department_service import (
    create_department,
    get_all_departments,
    get_department,
    update_department,
    delete_department
)

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED
)
def add_department(
    department: DepartmentCreate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    result = create_department(
        department,
        db
    )

    if not result["status"]:
        raise HTTPException(
            status_code=400,
            detail=result["message"]
        )

    return result


@router.get(
    "/",
    response_model=list[DepartmentResponse]
)
def all_departments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return get_all_departments(db)


@router.get(
    "/{department_id}",
    response_model=DepartmentResponse
)
def department_by_id(
    department_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    department = get_department(
        department_id,
        db
    )

    if not department:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    return department

@router.put(
    "/{department_id}",
    response_model=DepartmentResponse
)
def edit_department(
    department_id: int,
    department: DepartmentUpdate,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    updated_department = update_department(
        department_id,
        department,
        db
    )

    if not updated_department:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    return updated_department


@router.delete("/{department_id}")
def remove_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_admin: User = Depends(get_current_admin)
):

    deleted = delete_department(
        department_id,
        db
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )

    return {
        "message": "Department deleted successfully."
    }