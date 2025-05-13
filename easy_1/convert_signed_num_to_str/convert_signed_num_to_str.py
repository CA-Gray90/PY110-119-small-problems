def signed_integer_to_string(integer):
    str_number = integer_to_string(abs(integer))

    if integer:  
        return '+' + str_number if integer > 0 else '-' + str_number

    return str_number
    # if integer > 0:
    #     return '+' + str_number
    # elif integer < 0:
    #     return '-' + str_number
    # else:
    #     return str_number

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

# Test cases:
print(signed_integer_to_string(4321) == "+4321")  # True
print(signed_integer_to_string(-123) == "-123")   # True
print(signed_integer_to_string(0) == "0")         # True