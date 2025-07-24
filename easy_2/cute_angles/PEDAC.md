## PEDAC: Cute Angles - Easy 2

# P
Problem Statement:
Write a function that takes a floating point number representing an angle
between 0 and 360 degrees and returns a string representing that angle in
degrees, minutes, and seconds.

Input:
- Floating point number representing an angle between 0 - 360 degrees
Output:
- String representation of that angle in degrees, minutes and seconds.

RULES:
Explicit:
- Use a degree symbol to represent degrees, `'` to represent minutes and `''` to
represent seconds
- There are:
    - 60 minutes in a degree
    - 60 seconds in a minute

Implicit:
- Floating point number inputs will always be positive and between 0 - 360
- 0.123 should be represented as `0` degrees etc. 360.124 as `360` etc

Questions:
- What is the degrees symbol?
    - DEGREE = "\u00B0"
- How do you get from a floating point number to the degrees, minutes and seconds?
    - 1. The integer part of the number is the degrees
        - e.g: 76.73 --> 76 (degrees)
    - 2. Take the remainder, and multiply it by the number of minutes in a degree (60)
        - e.g: 0.73 * 60 = 43.8 minutes
    - 3. Take the decimal part of the previous number and multiply that by 60 to
    get the seconds
        - e.g: 0.8 * 60 == 48 seconds
    - 4. The answer to the above example is `76°43'48"`

- How do we format the answer?
    - From the test cases:
        - "254°35'59\"", need to use an `escape sequence` to use the double quotes: `\""`
- How do we format a single digit minute or second to double digits?
    - e.g: `5'` to `05'`, `0` to `00`
        - Use f-string formatting technique: f'{5:02d} 'Integer format specifier'
            - `0` is what is being used for the padding
            - `2` is how many places the final number will be
            - `d` is specifying to represent as decimal base 10
        - Formatting `5`: f'{5:02d}'

# E
Test cases:

All of these examples should print True
print(dms(30) == "30°00'00\"")
print(dms(76.73) == "76°43'48\"")
print(dms(254.6) == "254°35'59\"" or dms(254.6) == "254°36'00\"")
print(dms(93.034773) == "93°02'05\"")
print(dms(0) == "0°00'00\"")
print(dms(360) == "360°00'00\"" or dms(360) == "0°00'00\"")

# Data Structure:
Assigning variables to degree, minute and seconds, then combining it with an
f-string to return that value.

Will need to coerce floats to ints and those to strings

# ALGORITHM:
1. SET Constants: Minutes in Degrees: 60, Seconds in minutes: 60
2. SET variable `degrees` to the integer part of the floating point num given
3. SET variable `minutes` to:
    - remainder of floating point num after `degrees` subtracted from it
    - remainder * minutes in degrees (60)
4. SET var `seconds` to:
    - remainder of `minutes` - integer part of `minutes`
    - remainder * seconds in minutes (60)
5. Combine the variables `degrees`, `minutes` and `seconds` into a string and
return it

# Refactor the code to work with numbers > 360 or < 0:
- -1 should be 359 (degrees)
- -10 would be 350 (degrees)

- 370 would be 10 (degrees)
- 400 would be 40 (degrees)

## PEDAC - Further exploration:
# P
- Can we use % 360 to work with negative numbers and positive numbers?
    - e.g: -1 % 360 = 359
        - if the nominator is negative the result will be negative with the %
        operator in Python
    - -12 % 360 = 348

# E
print(dms(-1))   # 359°00'00"
print(dms(400))  # 40°00'00"
print(dms(-40))  # 320°00'00"
print(dms(-420)) # 300°00'00"

# A
- SET a constant TOTAL_DEGREES = 360
- To get degrees from the input float:
    - Use the modulus operator to get the remainder of the int(float) / TOTAL_DEGREES
        - float % TOTAL_DEGREES
        - -1 % 360 = 359

    - -1.4 --> 359.4
