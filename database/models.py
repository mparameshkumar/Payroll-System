# database/models.py

from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    Date,
    Time,
    TIMESTAMP,
    ForeignKey
)

from sqlalchemy.sql import func

Base = declarative_base()


# =========================
# EMPLOYEE TABLE
# =========================
class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(Integer, primary_key=True, index=True)

    employee_code = Column(String(20), unique=True, nullable=False)

    full_name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True)

    phone = Column(String(15))

    department = Column(String(50))

    designation = Column(String(50))

    hourly_rate = Column(Numeric(10, 2), nullable=False)

    bonus = Column(Numeric(10, 2), default=0)

    deductions = Column(Numeric(10, 2), default=0)

    joining_date = Column(Date)

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )


# =========================
# ATTENDANCE TABLE
# =========================
class Attendance(Base):
    __tablename__ = "attendance"

    attendance_id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.employee_id", ondelete="CASCADE")
    )

    attendance_date = Column(Date, nullable=False)

    check_in = Column(Time, nullable=False)

    check_out = Column(Time, nullable=False)

    working_hours = Column(Numeric(5, 2))

    overtime_hours = Column(Numeric(5, 2), default=0)

    status = Column(String(20), default="Present")

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )


# =========================
# PAYROLL TABLE
# =========================
class Payroll(Base):
    __tablename__ = "payroll"

    payroll_id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("employees.employee_id", ondelete="CASCADE")
    )

    payroll_month = Column(String(20), nullable=False)

    total_working_hours = Column(Numeric(10, 2))

    total_overtime_hours = Column(Numeric(10, 2))

    gross_salary = Column(Numeric(12, 2))

    total_bonus = Column(Numeric(10, 2))

    total_deductions = Column(Numeric(10, 2))

    net_salary = Column(Numeric(12, 2))

    generated_on = Column(
        TIMESTAMP,
        server_default=func.now()
    )


# =========================
# SALARY SLIP TABLE
# =========================
class SalarySlip(Base):
    __tablename__ = "salary_slips"

    slip_id = Column(Integer, primary_key=True, index=True)

    payroll_id = Column(
        Integer,
        ForeignKey("payroll.payroll_id", ondelete="CASCADE")
    )

    generated_file = Column(String(255))

    generated_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )