from calculation.reports import get_shifts


def get_chart_data():
    salaries_by_login = {}

    for shift in get_shifts():
        login = shift["login"]
        salaries_by_login[login] = salaries_by_login.get(login, 0) + shift["salary"]

    return sorted(salaries_by_login.items())
