from datetime import datetime
from pathlib import Path


SHIFTS = []


def add_shift(login, seconds, salary):
    shift = {
        "login": login,
        "seconds": round(seconds, 2),
        "salary": round(salary, 2),
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    SHIFTS.append(shift)
    return shift.copy()


def get_shifts():
    return [shift.copy() for shift in SHIFTS]


def get_salary_report_lines():
    if not SHIFTS:
        return ["Отчётов пока нет."]

    return [
        f"{shift['login']} - {shift['salary']:.2f} руб."
        for shift in SHIFTS
    ]


def save_daily_report():
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    report_date = datetime.now().strftime("%Y-%m-%d")
    report_path = reports_dir / f"salary_report_{report_date}.txt"

    with report_path.open("w", encoding="utf-8") as file:
        file.write("\n".join(get_salary_report_lines()))
        file.write("\n")

    return str(report_path)
