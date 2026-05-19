# modules/employee.py

import streamlit as st
import pandas as pd
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from database.db_config import engine


def employee_page():

    st.title("👨 Employee Management")

    # =========================
    # ADD EMPLOYEE FORM
    # =========================

    with st.form("employee_form"):

        st.subheader("Add New Employee")

        col1, col2 = st.columns(2)

        employee_code = col1.text_input("Employee Code")
        full_name = col2.text_input("Full Name")

        email = col1.text_input("Email")
        phone = col2.text_input("Phone")

        department = col1.text_input("Department")
        designation = col2.text_input("Designation")

        hourly_rate = col1.number_input(
            "Hourly Rate",
            min_value=0.0
        )

        bonus = col2.number_input(
            "Bonus",
            min_value=0.0
        )

        deductions = col1.number_input(
            "Deductions",
            min_value=0.0
        )

        joining_date = col2.date_input("Joining Date")

        submit = st.form_submit_button("Add Employee")

        if submit:

            if not employee_code.strip() or not full_name.strip() or not email.strip():
                st.error("⚠️ Employee Code, Full Name, and Email are required fields.")
            else:
                query = text("""
                    INSERT INTO employees (
                        employee_code,
                        full_name,
                        email,
                        phone,
                        department,
                        designation,
                        hourly_rate,
                        bonus,
                        deductions,
                        joining_date
                    )

                    VALUES (
                        :employee_code,
                        :full_name,
                        :email,
                        :phone,
                        :department,
                        :designation,
                        :hourly_rate,
                        :bonus,
                        :deductions,
                        :joining_date
                    )
                """)

                try:
                    with engine.begin() as conn:
                        conn.execute(query, {
                            "employee_code": employee_code.strip(),
                            "full_name": full_name.strip(),
                            "email": email.strip(),
                            "phone": phone.strip(),
                            "department": department.strip(),
                            "designation": designation.strip(),
                            "hourly_rate": hourly_rate,
                            "bonus": bonus,
                            "deductions": deductions,
                            "joining_date": joining_date
                        })

                    st.success("✅ Employee Added Successfully!")
                    st.rerun()
                except IntegrityError as e:
                    err_msg = str(e.orig)
                    if "employee_code" in err_msg:
                        st.error(f"⚠️ An employee with Employee Code '{employee_code}' already exists. Please use a unique Employee Code.")
                    elif "email" in err_msg:
                        st.error(f"⚠️ An employee with Email '{email}' already exists. Please use a unique Email address.")
                    else:
                        st.error(f"⚠️ Database error: {err_msg}")

    st.divider()

    # =========================
    # VIEW EMPLOYEES
    # =========================

    st.subheader("📋 Employee Records")

    df = pd.read_sql(
        "SELECT * FROM employees ORDER BY employee_id DESC",
        engine
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    # =========================
    # UPDATE EMPLOYEE
    # =========================

    st.subheader("✏️ Update Employee")

    if not df.empty:
        with st.form("update_employee_form"):

            col1, col2 = st.columns(2)

            update_employee_id = col1.selectbox(
                "Select Employee ID",
                df["employee_id"]
            )

            new_hourly_rate = col2.number_input(
                "New Hourly Rate",
                min_value=0.0
            )

            update = st.form_submit_button("Update Hourly Rate")

            if update:

                query = text("""
                    UPDATE employees
                    SET hourly_rate = :hourly_rate
                    WHERE employee_id = :employee_id
                """)

                with engine.begin() as conn:
                    conn.execute(query, {
                        "hourly_rate": new_hourly_rate,
                        "employee_id": int(update_employee_id)
                    })

                st.success("✅ Employee updated successfully!")
                st.rerun()
    else:
        st.info("No employees available to update.")

    # =========================
    # DELETE EMPLOYEE
    # =========================

    st.divider()

    st.subheader("🗑 Delete Employee")

    if not df.empty:
        employee_ids = df["employee_id"].tolist()

        selected_id = st.selectbox(
            "Select Employee ID",
            employee_ids
        )

        if st.button("Delete Employee"):

            delete_query = text("""
                DELETE FROM employees
                WHERE employee_id = :employee_id
            """)

            with engine.begin() as conn:
                conn.execute(
                    delete_query,
                    {
                        "employee_id": int(selected_id)
                    }
                )

            st.success("✅ Employee Deleted Successfully!")
            st.rerun()
    else:
        st.info("No employees available to delete.")