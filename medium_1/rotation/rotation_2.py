# def rotate_list(lst):
#     return None if not isinstance(lst, list) else lst[1:] + lst[0:1]

# def rotate_rightmost_digits(num, count):
#     str_num = str(num)
#     lst = [digit for digit in str_num[-count:]]

#     result_str = str_num[:-count] + ''.join(rotate_list(lst))
#     return int(result_str)

def rotate_str(str):
    return str[1:] + str[0:1]

def rotate_rightmost_digits(num, count):
    str_num = str(num)
    rotate_part = str_num[-count:]

    result_str = str_num[:-count] + rotate_str(rotate_part)
    return int(result_str)

# Other students solution:
# Coerce to a list of str numbers, then use list methods to rotate specific part:

# def rotate_rightmost_digits(num, count):
#     num_lst = list(str(num))
#     num_lst.append(num_lst.pop(-count))

#     return int(''.join(num_lst))

# Test Cases:
print(rotate_rightmost_digits(735291, 2) == 735219)  # True
print(rotate_rightmost_digits(735291, 3) == 735912)  # True
print(rotate_rightmost_digits(735291, 1) == 735291)  # True
print(rotate_rightmost_digits(735291, 4) == 732915)  # True
print(rotate_rightmost_digits(735291, 5) == 752913)  # True
print(rotate_rightmost_digits(735291, 6) == 352917)  # True
print(rotate_rightmost_digits(1200, 3) == 1002)      # True
