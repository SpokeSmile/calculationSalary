from constants import *
import calculation.counterTime as counterTime

def check_credentials(login, password):
    for user in USERS:
        if login == user["login"] and password == user["password"]:
            counterTime.start_counter()
            return True

    return False
