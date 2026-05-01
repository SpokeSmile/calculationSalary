from datetime import datetime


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
