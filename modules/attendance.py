# modules/attendance.py

import streamlit as st
import pandas as pd
from sqlalchemy import text
from database.db_config import engine
from datetime import datetime


def attendance_page():

    st.title("📅 Attendance Management")

    employees = pd.read_sql(
        "SELECT employee_id, full_name FROM employees",
        engine
    )

    if employees.empty:
        st.warning("No employees found.")
        return

    employee_map = {
        row["full_name"]: row["employee_id"]
        for _, row in employees.iterrows()
    }

    with st.form("attendance_form"):

        employee_name = st.selectbox(
            "Select Employee",
            list(employee_map.keys())
        )

        attendance_date = st.date_input("Attendance Date")

        check_in = st.time_input("Check In")

        check_out = st.time_input("Check Out")

        submit = st.form_submit_button("Save Attendance")

        if submit:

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
            ).total_seconds() / 3600

            overtime = max(0, total_hours - 8)

            query = text("""
                INSERT INTO attendance (
                    employee_id,
                    attendance_date,
                    check_in,
                    check_out,
                    working_hours,
                    overtime_hours
                )

                VALUES (
                    :employee_id,
                    :attendance_date,
                    :check_in,
                    :check_out,
                    :working_hours,
                    :overtime_hours
                )
            """)

            with engine.begin() as conn:
                conn.execute(query, {
                    "employee_id": employee_map[employee_name],
                    "attendance_date": attendance_date,
                    "check_in": check_in,
                    "check_out": check_out,
                    "working_hours": total_hours,
                    "overtime_hours": overtime
                })

            st.success("✅ Attendance Saved Successfully!")

    st.divider()

    df = pd.read_sql("""
        SELECT
            a.attendance_id,
            e.full_name,
            a.attendance_date,
            a.check_in,
            a.check_out,
            a.working_hours,
            a.overtime_hours
        FROM attendance a
        JOIN employees e
        ON a.employee_id = e.employee_id
        ORDER BY a.attendance_id DESC
    """, engine)

    st.dataframe(df, use_container_width=True)