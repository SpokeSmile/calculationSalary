import time

def start_counter():
    return time.time()

def get_elapsed_time(start_time):
    return time.time() - start_time

def format_elapsed_time(seconds):
    total_seconds = int(seconds)
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds_left = total_seconds % 60

    return f"{hours:02d}:{minutes:02d}:{seconds_left:02d}"
