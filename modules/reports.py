# modules/reports.py

import streamlit as st
import pandas as pd
from database.db_config import engine


def reports_page():

    st.title("📊 Payroll Reports")

    payroll_df = pd.read_sql("""
        SELECT
            p.payroll_id,
            e.full_name,
            p.payroll_month,
            p.total_working_hours,
            p.total_overtime_hours,
            p.gross_salary,
            p.net_salary,
            p.generated_on

        FROM payroll p

        JOIN employees e
        ON p.employee_id = e.employee_id

        ORDER BY p.payroll_id DESC
    """, engine)

    if payroll_df.empty:
        st.warning("No payroll reports found.")
        return

    st.dataframe(
        payroll_df,
        use_container_width=True
    )

    csv = payroll_df.to_csv(index=False)

    st.download_button(
        label="⬇ Download CSV Report",
        data=csv,
        file_name="payroll_report.csv",
        mime="text/csv"
    )