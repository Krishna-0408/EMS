from sqlalchemy.orm import Session

from app.database.models import Employee, User, Department
from app.schemas.employee_schema import EmployeeCreate, EmployeeUpdate
from sqlalchemy import or_


def create_employee(employee: EmployeeCreate, db: Session):

    existing_employee = (
        db.query(Employee)
        .filter(Employee.employee_code == employee.employee_code)
        .first()
    )

    if existing_employee:
        return {
            "status": False,
            "message": "Employee code already exists."
        }

    user = (
        db.query(User)
        .filter(User.id == employee.user_id)
        .first()
    )

    if not user:
        return {
            "status": False,
            "message": "User not found."
        }

    department = (
        db.query(Department)
        .filter(Department.id == employee.department_id)
        .first()
    )

    if not department:
        return {
            "status": False,
            "message": "Department not found."
        }

    new_employee = Employee(
        employee_code=employee.employee_code,
        phone=employee.phone,
        address=employee.address,
        salary=employee.salary,
        joining_date=employee.joining_date,
        user_id=employee.user_id,
        department_id=employee.department_id
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return {
        "status": True,
        "message": "Employee created successfully.",
        "data": new_employee
    }





def get_all_employees(
    db: Session,
    search: str = None,
    page: int = 1,
    limit: int = 10
):
    query = (
        db.query(Employee)
        .join(User, Employee.user_id == User.id)
    )

    if search:
        query = query.filter(
            or_(
                Employee.employee_code.ilike(f"%{search}%"),
                Employee.phone.ilike(f"%{search}%"),
                User.full_name.ilike(f"%{search}%"),
                User.email.ilike(f"%{search}%")
            )
        )

    total_records = query.count()

    employees = (
        query
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return {
        "total_records": total_records,
        "page": page,
        "limit": limit,
        "employees": employees
    }


def get_employee(employee_id: int, db: Session):
    return (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )


def update_employee(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session
):

    db_employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )

    if not db_employee:
        return None

    update_data = employee.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_employee, key, value)

    db.commit()
    db.refresh(db_employee)

    return db_employee


def delete_employee(employee_id: int, db: Session):

    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )

    if not employee:
        return False

    db.delete(employee)
    db.commit()

    return True