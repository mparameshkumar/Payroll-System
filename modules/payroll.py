# modules/payroll.py

import streamlit as st
import pandas as pd
from sqlalchemy import text
from database.db_config import engine


def payroll_page():

    st.title("💰 Payroll Processing")

    query = """
        SELECT
            e.employee_id,
            e.full_name,
            e.hourly_rate,
            e.bonus,
            e.deductions,
            COALESCE(SUM(a.working_hours),0) AS total_hours,
            COALESCE(SUM(a.overtime_hours),0) AS overtime_hours

        FROM employees e

        LEFT JOIN attendance a
        ON e.employee_id = a.employee_id

        GROUP BY
            e.employee_id,
            e.full_name,
            e.hourly_rate,
            e.bonus,
            e.deductions
    """

    df = pd.read_sql(query, engine)

    if df.empty:
        st.warning("No payroll data found.")
        return

    df["gross_salary"] = (
        df["hourly_rate"] * df["total_hours"]
    )

    df["net_salary"] = (
        df["gross_salary"]
        + df["bonus"]
        - df["deductions"]
    )

    st.dataframe(df, use_container_width=True)

    st.divider()

    if st.button("Generate Payroll"):

        insert_query = text("""
            INSERT INTO payroll (
                employee_id,
                payroll_month,
                total_working_hours,
                total_overtime_hours,
                gross_salary,
                total_bonus,
                total_deductions,
                net_salary
            )

            VALUES (
                :employee_id,
                :payroll_month,
                :total_working_hours,
                :total_overtime_hours,
                :gross_salary,
                :total_bonus,
                :total_deductions,
                :net_salary
            )
        """)

        with engine.begin() as conn:

            for _, row in df.iterrows():

                conn.execute(insert_query, {

                    "employee_id": int(row["employee_id"]),

                    "payroll_month": "May-2026",

                    "total_working_hours": float(row["total_hours"]),

                    "total_overtime_hours": float(row["overtime_hours"]),

                    "gross_salary": float(row["gross_salary"]),

                    "total_bonus": float(row["bonus"]),

                    "total_deductions": float(row["deductions"]),

                    "net_salary": float(row["net_salary"])
                })

        st.success("✅ Payroll Generated Successfully!")