from constants import USERS

def check_credentials(login, password):
    for user in USERS:
        if login == user["login"] and password == user["password"]:
            return user.copy()

    return None
