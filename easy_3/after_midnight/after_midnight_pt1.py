# MINUTES_IN_HR = 60
# HRS_IN_DAY = 24

# def time_of_day(i):
#     minutes = i % MINUTES_IN_HR
#     hrs = (i // MINUTES_IN_HR) % HRS_IN_DAY

#     return f'{hrs:02d}:{minutes:02d}'

# LS Solution:

# MINUTES_PER_HOUR = 60
# HOURS_PER_DAY = 24
# MINUTES_PER_DAY = HOURS_PER_DAY * MINUTES_PER_HOUR

# def format_time(hours, minutes):
#     return f"{hours:02d}:{minutes:02d}"

# def time_of_day(delta_minutes):
#     while delta_minutes < 0:
#         delta_minutes += MINUTES_PER_DAY
#     delta_minutes = delta_minutes % MINUTES_PER_DAY
#     hours = delta_minutes // MINUTES_PER_HOUR
#     minutes = delta_minutes % MINUTES_PER_HOUR

#     return format_time(hours, minutes)

# Further exploration, using the datetime module:
from datetime import timedelta, datetime

def time_of_day(delta_time):
    time = timedelta(minutes=delta_time)
    start = datetime(2025, 6, 1)
    result_time = start + time
    return result_time.strftime('%A, %H:%M')

# Test Cases:
print(time_of_day(0))# == "00:00")        # True
print(time_of_day(-3))# == "23:57")       # True
print(time_of_day(35))# == "00:35")       # True
print(time_of_day(-1437))# == "00:03")    # True
print(time_of_day(3000))# == "02:00")     # True
print(time_of_day(800))# == "13:20")      # True
print(time_of_day(-4231))# == "01:29")    # True
print(time_of_day(-125))# == "21:55")    # True