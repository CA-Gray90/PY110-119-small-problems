DEGREE = "\u00B0"
SECONDS_IN_MINUTE = 60
MINUTES_IN_DEGREE = 60
TOTAL_DEGREES = 360

def pad_to_two_digits(num):
    str_num = str(num)
    if len(str_num) < 2:
        return '0' + str_num
    return num

def get_degrees(num):
    if abs(num) > TOTAL_DEGREES:
        return int(num % 360)
    elif num < 0:
        return int(TOTAL_DEGREES + num)
    return int(num)

def dms(num):
    degrees = get_degrees(num)
    minutes_float = (num - int(num)) * MINUTES_IN_DEGREE
    minutes = int(minutes_float)
    seconds = int((minutes_float - minutes)* SECONDS_IN_MINUTE)

    return f"{degrees}{DEGREE}{pad_to_two_digits(minutes)}'"\
        f"{pad_to_two_digits(seconds)}\""

# test get_degrees
# print(get_degrees(-1) == 359)
# print(get_degrees(30) == 30)
# print(get_degrees(0) == 0)
# print(get_degrees(400) == 40)
# print(get_degrees(-400) == 320)

# Further exploration, working with negative numbers and numbers greater than
# 360.

# PCODE:
# 1. If the number is greater than 360, subtract 360 from it to get the degrees
# 2. If the number is less than zero (negative), add the negative number to 360
    # i.e number = -1, 360 + (-1) = 359 degrees
# 3. Round the result down to a whole number
# 4. return this number

# Solution 2 after looking at various solutions and formatting methods:

def dms(num):
    degrees = int(num % TOTAL_DEGREES)
    minutes_float = (num - int(num)) * MINUTES_IN_DEGREE
    minutes = int(minutes_float)
    seconds = int((minutes_float - minutes) * SECONDS_IN_MINUTE)

    return f"{degrees}{DEGREE}{minutes:02d}'{seconds:02d}\""

# All of these examples should print True
print(dms(-1) == "359°00'00\"")
print(dms(400) == "40°00'00\"")
print(dms(-40) == "320°00'00\"")
print(dms(-420) == "300°00'00\"")
print(dms(30) == "30°00'00\"")
print(dms(76.73) == "76°43'48\"")
print(dms(254.6) == "254°35'59\"" or dms(254.6) == "254°36'00\"")
print(dms(93.034773) == "93°02'05\"")
print(dms(0) == "0°00'00\"")
print(dms(360) == "360°00'00\"" or dms(360) == "0°00'00\"")