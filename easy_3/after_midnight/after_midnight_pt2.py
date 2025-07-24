MINS_PER_HR = 60
SECS_PER_MIN = 60
HRS_IN_DAY = 24
MINS_IN_DAY = 1440

# def after_midnight(t_str):
#     t_units = t_str.split(':')
#     mins_from_hrs = (int(t_units[0]) % HRS_IN_DAY) * MINS_PER_HR
#     mins = int(t_units[1])
#     return mins_from_hrs + mins

# # LS solution refactored by me slightly:
# def after_midnight(t_str):
#     hours, mins = [int(unit) for unit in t_str.split(':')] # tuple unpacking, more explicit using 'hrs' and 'mins'
#     return ((hours % HRS_IN_DAY) * MINS_PER_HR) + mins

def before_midnight(t_str):
    return (MINS_IN_DAY - after_midnight(t_str)) % MINS_IN_DAY

# Further exploration:
from datetime import datetime 

def after_midnight(t_str):
    # Convert '24:00' to '00:00'
    if t_str[0:2] == '24':
        t_str = '00' + t_str[2:]

    dt_obj = datetime.strptime(t_str, '%H:%M')
    timedelta = dt_obj - datetime(1900, 1, 1)
    return timedelta.total_seconds() // SECS_PER_MIN

# Test Cases:
print(after_midnight("00:00") == 0)     # True
print(before_midnight("00:00") == 0)    # True
print(after_midnight("12:34") == 754)   # True
print(before_midnight("12:34") == 686)  # True
print(after_midnight("24:00") == 0)     # True
print(before_midnight("24:00") == 0)    # True