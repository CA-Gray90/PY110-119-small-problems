# Write a function that converts a non-negative integer value
# (e.g., 0, 1, 2, 3, and so on) to the string representation of that integer.

def integer_to_string(integer):
    CONVERSION_DICT = {
        1 : '1',
        2 : '2',
        3 : '3',
        4 : '4',
        5 : '5',
        6 : '6',
        7 : '7',
        8 : '8',
        9 : '9',
        0 : '0'
    }

    result = ''

    while True:
        integer, remainder = divmod(integer, 10)
        result += CONVERSION_DICT[remainder]
        if not integer:
            break

    return result[::-1]


# PCODE:
# 1. Create a function that converts a single int to a str digit
    # Use a conversion dictionary inside a function
# 2. Take the number, modulo by 10.
# 3. Convert the result to string, insert that string num to the start of a list
# 4. Take the number and perform integer division 
# 5. Repeat step 2 - 4. Use a while loop? While number is greater or equal to 1?
# 6. Join together the list of str numbers and return the result

# Test Cases:
print(integer_to_string(4321) == "4321")              # True
print(integer_to_string(0) == "0")                    # True
print(integer_to_string(5000) == "5000")              # True
print(integer_to_string(1234567890) == "1234567890")  # True