# Write a function that takes a floating point number representing an angle
# between 0 and 360 degrees and returns a string representing that angle in
# degrees, minutes, and seconds.

# There are 60 minutes in a degree, and 60 seconds in a minute.

# First solution:

# DEGREE = "\u00B0"

# def dms(number):
#     degrees = int(number) # --> 76
#     minutes_float = (number - degrees) * 60
#     minutes = int(minutes_float)
#     seconds = int((minutes_float - minutes) * 60)

#     if len(str(minutes)) == 1:
#         minutes = '0' + str(minutes)
#     if len(str(seconds)) == 1:
#         seconds = '0' + str(seconds)

#     return f"{degrees}{DEGREE}{minutes}'{seconds}\""

# Avoid magic numbers. Use constants for them.

DEGREE = "\u00B0"
SECONDS_IN_MINUTE = 60
MINUTES_IN_DEGREE = 60

def format_number(num):
    str_num = str(num)
    if len(str_num) < 2:
        return '0' + str_num
    return num

def dms(num):
    degrees = int(num)
    minutes_float = (num - degrees) * MINUTES_IN_DEGREE
    minutes = int(minutes_float)
    seconds = int((minutes_float - minutes)* SECONDS_IN_MINUTE)

    return f"{degrees}{DEGREE}{format_number(minutes)}'{format_number(seconds)}\""
    

# PCODE:
# Get the integer part of the decimal and assign it to a variable degrees --> 76
# Take the left over, times that by 60 to get the minutes. 
    # Assign the integer part of that number to a variable minutes --> 43
# Times the remainder by 60 again to get the seconds and assign that to a a variable  --> 48
# 

# Test Cases:
# All of these examples should print True
print(dms(30))# == "30°00'00\"")
print(dms(76.73))# == "76°43'48\"")
print(dms(254.6) == "254°35'59\"" or dms(254.6) == "254°36'00\"")
print(dms(93.034773) == "93°02'05\"")
print(dms(0) == "0°00'00\"")
print(dms(360) == "360°00'00\"" or dms(360) == "0°00'00\"")