## PEDAC - Convert a str to a signed number
Problem Statement:
Write a function that takes a string of digits and returns the appropriate
number as an integer. The string may have a leading + or - sign. Return the appropriate
positive or negative number.

Intputs:
- str number that may or may not have a `+` or `-` sign at the front

Outputs:
- Appropriate positive or negative number

RULES:
Explicit:
- Always be give a valid string argument
- May or may not have a sign at the front
- Cannot use any of the standard conversion functions such as `int` or `str`
- If there is no sign, return a positive number

Implicit:
- A positive int won't have a sign, only the negative will

# E
print(string_to_signed_integer("4321") == 4321)  # True
print(string_to_signed_integer("-570") == -570)  # True
print(string_to_signed_integer("+100") == 100)   # True

# D - Data Structure
- Dict for converting values

# A - Algorithm
1. Check whether the first char of the argument is a `+` or `-`
2. If it is a `+`:
    - Convert the rest of the str (without the `+`) to an int using our function
    - return the result
3. If it is a `-`:
    - Convert the rest of the str to an int
    - subtract this result from 0 and return that result
4. In all other cases:
    - Convert the str to an int using our function, return the result
