import re
from datetime import date

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def not_empty(value: str, field: str):
    if not value or not value.strip():
        raise ValueError(f"{field} no puede estar vacío")
    return value.strip()

def valid_email(email: str):
    if email and not _EMAIL_RE.match(email):
        raise ValueError("Email inválido")
    return email

def positive_money(amount: float):
    if amount is None or float(amount) < 0:
        raise ValueError("El salario debe ser >= 0")
    return float(amount)

def positive_hours(hours: float):
    if hours is None or float(hours) <= 0:
        raise ValueError("Las horas deben ser > 0")
    return float(hours)

def valid_date(d: date):
    if not isinstance(d, date):
        raise ValueError("Fecha inválida")
    return d
