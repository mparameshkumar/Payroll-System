# utils/validations.py

import re


# =========================
# VALIDATE EMAIL
# =========================
def validate_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)


# =========================
# VALIDATE PHONE NUMBER
# =========================
def validate_phone(phone):

    pattern = r'^[0-9]{10}$'

    return re.match(pattern, phone)


# =========================
# VALIDATE EMPLOYEE CODE
# =========================
def validate_employee_code(code):

    pattern = r'^[A-Z]{3}[0-9]{3}$'

    return re.match(pattern, code)


# =========================
# VALIDATE REQUIRED FIELDS
# =========================
def validate_required_fields(data):

    for value in data.values():

        if value is None:
            return False

        if str(value).strip() == "":
            return False

    return True


# =========================
# VALIDATE POSITIVE NUMBER
# =========================
def validate_positive_number(value):

    return float(value) >= 0