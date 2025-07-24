#### PEDAC - After Midnight (pt1) *easy3*

# P
Problem Statement:
The time of day can be represented as the number of minutes before or after midnight.
If the number of minutes is positive, the time is after midnight. If the number of minutes
is negative, the time is before midnight.

Write a function that takes a time using this minute-based format and returns
the time of day in 24-hour format (hh:mm). Your function should work with any
integer input.

Inputs:
- Time of day as represented by an integer either positive -> After midnight, or
negative -> before midnight. Midnight would be 0.

Outputs:
- Time of day in the 24hr format (hh:mm)

RULES:
Explicit: 
- Always be given either a positive or negative integer
- Must return in 24 hr format
- Cannot use python datetime module
- Disregard standard time, daylight savings and other complications

Implicit:
- Return a string
- 0 should be represented as 00:00, 1 as 00:01, -1 as 23:59

Questions:
- Will integers given be within 24 hours? or will it sometimes be over 24 hrs?

# E
print(time_of_day(0) == "00:00")        # True
print(time_of_day(-3) == "23:57")       # True
print(time_of_day(35) == "00:35")       # True
print(time_of_day(-1437) == "00:03")    # True
print(time_of_day(3000) == "02:00")     # True
print(time_of_day(800) == "13:20")      # True
print(time_of_day(-4231) == "01:29")    # True

# D

# A
modulo work here? to get minutes
10 % 60 = 10
62 % 60 = 2
etc...

-10 % 60 = 50
-125 % 60 = 55

integer division to get hour?
10 // 60 = 0
125 // 60 = 2

negative numbers: 
24 + (-10 // 60) = 23
24 + (-125 // 60) = 21

formatting answer:
# P 
represent an integer as a string in the format: '00'

1. f'{number:02d}'

number = 1
print(f'{number:02d}') # '01'

High Level Algorithm:
1. Get the minutes by using the modulo operator to divide the integer given by 60 (MINUTES_IN_HR)
2. Get the hour by using integer division and adding the result to 24 (HOURS_IN_DAY)
3. Return the answer by combining the hour and minutes and formatting it correctly

#### FURTHER EXPLORATION pt1
# P
How would you approach this problem if you could use Python's datetime class?
Suppose you also needed to consider the day of the week? (Assume that delta_minutes
is the number of minutes before or after midnight between Saturday and Sunday;
in such a function, a delta_minutes value of -4231 would need to produce a
return value of Thursday 01:29.)

# E
-4231 = Thursday 01:29

delta_minutes is the number of minutes before or after midnight saturday and sunday:

10 = Sunday 00:10
125 = Sunday 02:05
-10 = Saturday 23:50
-1505 = Friday 22:55
-4231 = Thursday 01:29
3000 = Tuesday 02:00

# D

# A
How does the datetime module work? What would be the appropriate methods to use?

timedelta module - timedelta will return an object with a <span of time> with day as integer and time as hours, minutes, seconds etc.
use minutes= keyword argument to pass in minutes to convert with timedelta()

We can then add the span of time from the timedelta object to the datetime object to get a new time.

then use formatting to return the string we want:
date.strftime() method to return time as a formatted string '%A, %H:%M' = e.g. monday, 01:23

#### PEDAC - After midnight pt2
# P
The time of day can be represented as the number of minutes before or after midnight. 
If the number of minutes is positive, the time is after midnight. If the number of minutes is negative, the time is before midnight.

Write two functions that each take a time of day in 24 hour format, and return
the number of minutes before and after midnight, respectively. Both functions
should return a value in the range 0 through 1439.

You may not use Python's datetime module.

Inputs:
- String representation of 24 hr time:
    - e.g. '23:05'

Outputs:
- One function outputs minutes after midnight as positive integer
- Other function outputs minutes before midnight as positive integer

RULES:
Explicit:
- Both functions should return value in range 0 - 1439 (total minutes in day)
- Cannot use pythons datetime module
- before_midnight returns minutes before midnight
- after_midnight returns mins before midnight
- Ignore daylight savings and other complications

Implicit:
- 24:00 should return 0
- 00:00 should return 0

Questions:

# E
Example outputs:
print(after_midnight("00:00") == 0)     # True
print(before_midnight("00:00") == 0)    # True
print(after_midnight("12:34") == 754)   # True
print(before_midnight("12:34") == 686)  # True
print(after_midnight("24:00") == 0)     # True
print(before_midnight("24:00") == 0)    # True

# D

# A
High Level (after_midnight):
1. Convert 24 hr time into total minutes
2. Return total minutes

High level (before_midnight)
1. Convert 24 hr time into total minutes
2. subtract total minutes from minutes in a day (1440)
3. Return result

# convert 24 hr time to minutes:
1. Seperate the 24 hr time into hrs and minutes
2. multiply hrs by 60 (mins per hr)
3. Add result to minutes
4. return result