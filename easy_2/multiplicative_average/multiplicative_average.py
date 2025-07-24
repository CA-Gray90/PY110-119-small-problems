def multiplicative_average(lst):
    result = 1
    for num in lst:
        result *= num
    result /= len(lst)

    return f'{result:.3f}'

# LS manual solution:
# def round_to_three_digits(number):                      # 7.5
#     rounded_number_as_str = str(round(number, 3))       #'7.500'
#     decimal_position = rounded_number_as_str.find('.')  # 1

#     while len(rounded_number_as_str) - decimal_position < 4: # 5 - 1 = 4 False
#         rounded_number_as_str += '0'

#     return rounded_number_as_str

# def multiplicative_average(numbers):
#     product = 1

#     for num in numbers:
#         product *= num

#     return round_to_three_digits(product / len(numbers))

# Test Cases:
# All of these examples should print True
print(multiplicative_average([3, 5]) == "7.500")
print(multiplicative_average([2, 5, 8]) == "26.667")
print(multiplicative_average([2, 5]) == "5.000")
print(multiplicative_average([1, 1, 1, 1]) == "0.250")
print(multiplicative_average([2, 5, 7, 11, 13, 17]) == "28361.667")
print(multiplicative_average([0]) == "0.000")