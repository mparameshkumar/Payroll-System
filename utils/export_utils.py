# utils/export_utils.py

import pandas as pd
import os


# =========================
# EXPORT DATAFRAME TO CSV
# =========================
def export_to_csv(
    dataframe,
    filename
):

    os.makedirs(
        "exports",
        exist_ok=True
    )

    path = f"exports/{filename}.csv"

    dataframe.to_csv(
        path,
        index=False
    )

    return path


# =========================
# EXPORT DATAFRAME TO EXCEL
# =========================
def export_to_excel(
    dataframe,
    filename
):

    os.makedirs(
        "exports",
        exist_ok=True
    )

    path = f"exports/{filename}.xlsx"

    dataframe.to_excel(
        path,
        index=False
    )

    return path


# =========================
# READ CSV FILE
# =========================
def read_csv_file(file):

    df = pd.read_csv(file)

    return df


# =========================
# READ EXCEL FILE
# =========================
def read_excel_file(file):

    df = pd.read_excel(file)

    return df