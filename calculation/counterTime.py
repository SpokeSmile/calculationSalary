import time

def start_counter():
    return time.time()

def get_elapsed_time(start_time):
    return time.time() - start_time