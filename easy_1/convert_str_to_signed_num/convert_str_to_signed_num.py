def string_to_signed_integer(string):
    match string[0]:
        case '+':
            return string_to_integer(string[1:])
        case '-':
            return 0 - string_to_integer(string[1:])
        case _:
            return string_to_integer(string)

def string_to_integer(string):
    int_result = 0

    for value in string:
        int_result = (int_result * 10) + int_from_str(value)
    
    return int_result

def int_from_str(str_number):
    digit_dict = {
        '0' : 0,
        '1' : 1,
        '2' : 2,
        '3' : 3,
        '4' : 4,
        '5' : 5,
        '6' : 6,
        '7' : 7,
        '8' : 8,
        '9' : 9
    }

    return digit_dict[str_number]

# Test Cases:
print(string_to_signed_integer("4321") == 4321)  # True
print(string_to_signed_integer("-570") == -570)  # True
print(string_to_signed_integer("+100") == 100)   # True