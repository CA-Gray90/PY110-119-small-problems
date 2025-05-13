def hexadecimal_to_integer(hex_num):
    result = 0
    # position = len(hex_num) - 1

    # for value in hex_num:
    #     converted_value = hex_str_to_int(value) * 16 ** position
    #     result += converted_value
    #     position -= 1

    for value in hex_num:
        result = (16 * result) + hex_str_to_int(value)
    
    return result

def hex_str_to_int(value):
    conversion_dict = {
        '0' : 0,
        '1' : 1,
        '2' : 2,
        '3' : 3,
        '4' : 4,
        '5' : 5,
        '6' : 6,
        '7' : 7,
        '8' : 8,
        '9' : 9,
        'a' : 10,
        'b' : 11,
        'c' : 12,
        'd' : 13,
        'e' : 14,
        'f' : 15
    }

    return conversion_dict[value.lower()]

# Test case:
print(hexadecimal_to_integer('2f') == 47)  # True
print(hexadecimal_to_integer('4D9f') == 19871)  # True