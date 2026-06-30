from sqlalchemy.orm import Session

from app.database.models import Department
from app.schemas.department_schema import (
    DepartmentCreate,
    DepartmentUpdate
)


def create_department(
    department: DepartmentCreate,
    db: Session
):

    existing_department = (
        db.query(Department)
        .filter(
            Department.department_name == department.department_name
        )
        .first()
    )

    if existing_department:
        return {
            "status": False,
            "message": "Department already exists."
        }

    new_department = Department(
        department_name=department.department_name,
        description=department.description
    )

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return {
        "status": True,
        "message": "Department created successfully.",
        "data": new_department
    }


def get_all_departments(db: Session):

    departments = db.query(Department).all()

    return departments


def get_department(
    department_id: int,
    db: Session
):

    return (
        db.query(Department)
        .filter(
            Department.id == department_id
        )
        .first()
    )


def update_department(
    department_id: int,
    department: DepartmentUpdate,
    db: Session
):

    db_department = (
        db.query(Department)
        .filter(
            Department.id == department_id
        )
        .first()
    )

    if not db_department:
        return None

    update_data = department.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_department, key, value)

    db.commit()
    db.refresh(db_department)

    return db_department


def delete_department(
    department_id: int,
    db: Session
):

    department = (
        db.query(Department)
        .filter(
            Department.id == department_id
        )
        .first()
    )

    if not department:
        return False

    db.delete(department)
    db.commit()

    return True