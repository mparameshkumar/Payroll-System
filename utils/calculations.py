# utils/calculations.py

from datetime import datetime


# =========================
# CALCULATE WORKING HOURS
# =========================
def calculate_working_hours(
    attendance_date,
    check_in,
    check_out
):

    check_in_dt = datetime.combine(
        attendance_date,
        check_in
    )

    check_out_dt = datetime.combine(
        attendance_date,
        check_out
    )

    total_hours = (
        check_out_dt - check_in_dt
    ).seconds / 3600

    return round(total_hours, 2)


# =========================
# CALCULATE OVERTIME
# =========================
def calculate_overtime(
    working_hours,
    standard_hours=8
):

    overtime = max(
        0,
        working_hours - standard_hours
    )

    return round(overtime, 2)


# =========================
# CALCULATE GROSS SALARY
# =========================
def calculate_gross_salary(
    hourly_rate,
    total_hours
):

    gross_salary = (
        float(hourly_rate)
        * float(total_hours)
    )

    return round(gross_salary, 2)


# =========================
# CALCULATE NET SALARY
# =========================
def calculate_net_salary(
    gross_salary,
    bonus,
    deductions
):

    net_salary = (
        float(gross_salary)
        + float(bonus)
        - float(deductions)
    )

    return round(net_salary, 2)


# =========================
# FULL PAYROLL CALCULATION
# =========================
def payroll_summary(
    hourly_rate,
    total_hours,
    bonus,
    deductions
):

    gross_salary = calculate_gross_salary(
        hourly_rate,
        total_hours
    )

    overtime = calculate_overtime(
        total_hours
    )

    net_salary = calculate_net_salary(
        gross_salary,
        bonus,
        deductions
    )

    return {
        "gross_salary": gross_salary,
        "overtime_hours": overtime,
        "net_salary": net_salary
    }