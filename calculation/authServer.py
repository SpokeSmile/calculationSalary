from constants import *
import calculation.counterTime as counterTime

def check_credentials(login, password):
    if login == VALID_LOGIN and password == VALID_PASSWORD:
        counterTime.start_counter()
        return True
    return False
