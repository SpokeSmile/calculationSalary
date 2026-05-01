def calculate_salary(seconds, hourly_rate):
    hours = seconds / 3600
    return round(hours * hourly_rate, 2)
