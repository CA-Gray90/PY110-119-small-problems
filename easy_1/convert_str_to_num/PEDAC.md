## PEDAC - Convert String to Number

# P
Problem Statement:
Write a function that takes a string of digits and returns the appropriate
number as an integer. 

Inputs:
- String of digits
Outputs:
- Same number as Integer Type

RULES:
Explicit:
- May NOT use any standard conversion functions such as `int`.
- Do not worry about leading `+` or `-` signs
- No invalid characters will be passed
- All characters passed will be numeric

Implicit:
- Returning an Int

Questions?

# E
print(string_to_integer("4321") == 4321)  # True
print(string_to_integer("570") == 570)    # True

No using of standard conversion functions...

# D - Data Structure
List to hold numbers?
dict to hold each 10th, 100th, etc place?
dict with string '0' to '9' with values 0 - 9

# A - Algorithm
1. Iterate through the number string in reverse
2. For each number, compare with a string key with same number as integer value
- Create a dict with string numbers as key, int numbers as value

3. Times each number by the appropriate power:
i.e: '2' == 2 * 1, '20' == 2 * 10, '200' = 2 * 100 etc
4. Add each new number to a result number
5. return the result

STEP 2:
SUBROUTINE:
- take a single string number, return the int number
- Use a dict to compare the string number to the string key and return its value (appropriate int number)

STEP 3:
SUBROUTINE:
- Take a single digit and a second power to number
- Initialize a power_number to integer 1  or (10**power_number)
- mutliply the single digit by 10 the approriate amount of times (according to power number)
- e.g: power number is 0, 2 * 1 = 2, power number is 1, 2 * 10 == 20, etc

# C

## PEDAC - Hexidecimal to Int (Further Exploration)

# P
Problem Statement:
Write a hexadecimal_to_integer function that converts a string representing a hexadecimal number to its integer value.

Inputs:
- Hexidecimal Number

Outputs:
- Integer

RULES:
Explicit:
- All values passed will be correct hexidecimal numbers
- Cannot use standard conversion functions such as `int`
- No `+` or `-` signs will be present
- Can include uppercase or lowercase letters

Implicit:

Questions:
- Hexidecimal number uses base 16 rather than base 10
    - 16 symbols to represent values;
        - 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A (10), B (11), C, D, E, F (15)
- Converting a hex to a decimal:
    - 1. Take each digit in the hex number
    - 2. Multiply it by 16 raised to the power of its position (starting at position 0 on the right)
    - 3. Add all the values together to get the decimal

# E
print(hexadecimal_to_integer('4D9f') == 19871)  # True

2F (Hex) to decimal:
First value: (2 * 16)  ** 1 (position)
second value: F = 15

result = 32 + 15
        = 47
2F (hex) = 47 in decimal

# D - Data Structure
- Dict for a conversion table
- Perhaps a list to hold values to sum up at the end for final result

# A - Algorithm
1. Iterate through the hex number, taking each digit/char, ignoring case.
2. Multiply each digit by 16, raised to the power of its position in the hex number
    - Furthest to the right is position 0, then 1, etc
    - 2F3; '3' is position 0, 'F' is position 1, etc
3. Add together each resulting value to get the final result

Detailed:
1. Initialize a result variable to integer 0
2. Iterate through the string representation of a hex number

3. Convert each number/value to an int using a dictionary conversion map
    - SUBROUTINE:
        - Take a str value, ignoring case, and pass it as a key to the conversion dict and return the appropriate value
        - Eg: '1' = 1, or 'F' = 15

4. Getting the value:
    - Take the value returned by Step 3 * 16, to the power of its position
    - Its position is how far from the right it is, starting from 0
    - To get a position, start a counter variable at the length of the hex number - 1, and increment it by -1 every time we iterate through the hex string

5. Add each value returned by step 4 to the result variable
6. return the result

