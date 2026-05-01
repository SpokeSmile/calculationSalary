from constants import USERS


def check_credentials(login, password):
    for user in USERS:
        if login == user["login"] and password == user["password"]:
            return user.copy()

    return None


def add_user(login, password):
    login = login.strip()

    if not login:
        return False, "Введите логин."

    if not password:
        return False, "Введите пароль."

    for user in USERS:
        if user["login"] == login:
            return False, "Пользователь с таким логином уже существует."

    USERS.append({"login": login, "password": password, "role": "employee"})
    return True, "Пользователь добавлен."
