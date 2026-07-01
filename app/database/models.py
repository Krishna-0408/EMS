from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    DECIMAL
)
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database.database import Base


# ==========================
# User Table
# ==========================
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    password = Column(String(255), nullable=False)

    role = Column(String(20), default="User")

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    # One User -> One Employee
    employee = relationship("Employee", back_populates="user", uselist=False)


# ==========================
# Department Table
# ==========================
class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)

    department_name = Column(String(100), unique=True, nullable=False)

    description = Column(String(255))

    employees = relationship("Employee", back_populates="department")


# ==========================
# Employee Table
# ==========================
class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)

    employee_code = Column(String(20), unique=True, nullable=False)

    phone = Column(String(15))

    address = Column(String(255))

    salary = Column(DECIMAL(10, 2))

    joining_date = Column(Date)

    user_id = Column(Integer, ForeignKey("users.id"))

    department_id = Column(Integer, ForeignKey("departments.id"))

    user = relationship("User", back_populates="employee")

    department = relationship("Department", back_populates="employees")


# ==========================
# OTP Table
# ==========================
class OTP(Base):

    __tablename__ = "otp"

    id = Column(Integer, primary_key=True, index=True)

    email = Column(String(100), nullable=False)

    otp = Column(String(6), nullable=False)

    expiry_time = Column(DateTime, nullable=False)

    is_verified = Column(Boolean, default=False)
    
# ==========================
# Blacklisted Token Table
# ==========================
class BlacklistedToken(Base):
    __tablename__ = "blacklisted_tokens"

    id = Column(Integer, primary_key=True, index=True)

    token = Column(String(500), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)