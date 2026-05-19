# modules/salary_slip.py

import streamlit as st
import pandas as pd
from database.db_config import engine
from fpdf import FPDF
import os


def salary_slip_page():

    st.title("📄 Salary Slip Generator")

    payroll_df = pd.read_sql("""
        SELECT
            p.payroll_id,
            e.full_name,
            p.payroll_month,
            p.total_working_hours,
            p.gross_salary,
            p.total_bonus,
            p.total_deductions,
            p.net_salary

        FROM payroll p

        JOIN employees e
        ON p.employee_id = e.employee_id
    """, engine)

    if payroll_df.empty:
        st.warning("No payroll records found.")
        return

    employee = st.selectbox(
        "Select Employee",
        payroll_df["full_name"].unique()
    )

    employee_data = payroll_df[
        payroll_df["full_name"] == employee
    ].iloc[0]

    if st.button("Generate Salary Slip"):

        pdf = FPDF()

        pdf.add_page()

        pdf.set_font("Arial", size=16)

        pdf.cell(200, 10,
                 txt="Employee Salary Slip",
                 ln=True,
                 align="C")

        pdf.ln(10)

        pdf.set_font("Arial", size=12)

        pdf.cell(
            200,
            10,
            txt=f"Employee: {employee_data['full_name']}",
            ln=True
        )

        pdf.cell(
            200,
            10,
            txt=f"Payroll Month: {employee_data['payroll_month']}",
            ln=True
        )

        pdf.cell(
            200,
            10,
            txt=f"Working Hours: {employee_data['total_working_hours']}",
            ln=True
        )

        pdf.cell(
            200,
            10,
            txt=f"Gross Salary: Rs. {employee_data['gross_salary']}",
            ln=True
        )

        pdf.cell(
            200,
            10,
            txt=f"Bonus: Rs. {employee_data['total_bonus']}",
            ln=True
        )

        pdf.cell(
            200,
            10,
            txt=f"Deductions: Rs. {employee_data['total_deductions']}",
            ln=True
        )

        pdf.cell(
            200,
            10,
            txt=f"Net Salary: Rs. {employee_data['net_salary']}",
            ln=True
        )

        os.makedirs("exports", exist_ok=True)

        filename = f"exports/{employee}_salary_slip.pdf"

        pdf.output(filename)

        with open(filename, "rb") as file:

            st.download_button(
                label="⬇ Download Salary Slip",
                data=file,
                file_name=f"{employee}_salary_slip.pdf",
                mime="application/pdf"
            )

        st.success("✅ Salary Slip Generated!")