# app.py

import streamlit as st
import plotly.express as px
import pandas as pd
from database.db_config import engine   

# =========================
# IMPORT MODULES
# =========================

from modules.employee import employee_page
from modules.attendance import attendance_page
from modules.payroll import payroll_page
from modules.reports import reports_page
from modules.salary_slip import salary_slip_page


# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Payroll Management System",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_css():

    with open(
        "assets/styles.css"
    ) as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# =========================
# SIDEBAR
# =========================

st.sidebar.title("💼 Employee Payroll Management System")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Employees",
        "Attendance",
        "Payroll",
        "Reports",
        "Salary Slips"
    ]
)

# =========================
# DASHBOARD
# =========================

if menu == "Dashboard":

    import pandas as pd
    from database.db_config import engine

    st.title("📊 Enterprise Dashboard")
    st.markdown("Welcome to the **Employee Attendance and Payroll System**. Real-time metrics and operation states are displayed below.")

    # =========================
    # FETCH DATA
    # =========================

    employees_df = pd.read_sql(
        "SELECT * FROM employees",
        engine
    )

    attendance_df = pd.read_sql(
        "SELECT * FROM attendance",
        engine
    )

    payroll_df = pd.read_sql(
        "SELECT * FROM payroll",
        engine
    )

    # =========================
    # KPI CALCULATIONS
    # =========================

    total_employees = len(employees_df)

    present_today = len(
        attendance_df[
            attendance_df["status"] == "Present"
        ]
    )

    total_payroll = 0

    if not payroll_df.empty:
        total_payroll = payroll_df[
            "net_salary"
        ].sum()

    total_overtime = 0

    if not attendance_df.empty:
        total_overtime = attendance_df[
            "overtime_hours"
        ].sum()

    # =========================
    # KPI CARDS
    # =========================

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Employees",
        total_employees
    )

    col2.metric(
        "Present Today",
        present_today
    )

    col3.metric(
        "Total Payroll",
        f"Rs. {round(total_payroll,2)}"
    )

    col4.metric(
        "Overtime Hours",
        round(total_overtime,2)
    )

    st.divider()

    st.subheader("📈 Operation Overview")

    st.info(
        "✅ All core attendance and payroll systems are running smoothly."
    )


    # =========================
    # DEPARTMENT CHART
    # =========================

    if not employees_df.empty:

        dept_count = employees_df[
            "department"
        ].value_counts().reset_index()

        dept_count.columns = [
            "Department",
            "Employees"
        ]

        fig = px.pie(
            dept_count,
            names="Department",
            values="Employees",
            title="Employees by Department",
            color_discrete_sequence=px.colors.qualitative.Safe
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#1e293b",
            title_font_size=16,
            title_font_family="'Inter', sans-serif"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# =========================
# EMPLOYEES
# =========================

elif menu == "Employees":
    employee_page()

# =========================
# ATTENDANCE
# =========================

elif menu == "Attendance":
    attendance_page()

# =========================
# PAYROLL
# =========================

elif menu == "Payroll":
    payroll_page()

# =========================
# REPORTS
# =========================

elif menu == "Reports":
    reports_page()

# =========================
# SALARY SLIPS
# =========================

elif menu == "Salary Slips":
    salary_slip_page()