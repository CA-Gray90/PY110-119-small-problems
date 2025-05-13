def string_to_integer(string):
    int_result = 0

    for idx, num in enumerate(string[::-1]):
        int_digit = get_int_num_from_str(num)
        multiplied_digit = powers_of_ten(int_digit, idx)
        int_result += multiplied_digit
    
    return int_result

def get_int_num_from_str(str_number):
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

def powers_of_ten(num, powers_num):
    if powers_num == 0:
        return num
    return num * (10 ** powers_num)

# print(powers_of_ten(4, 0)) # 4
# print(powers_of_ten(0, 2)) # 900
# print(powers_of_ten(4, 1)) # 40
# print(powers_of_ten(3, 5)) # 300000

# Examples:
print(string_to_integer("4321") == 4321)  # True
print(string_to_integer("570") == 570)    # True