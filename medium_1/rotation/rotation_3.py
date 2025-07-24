def rotate_lst(lst):
    return lst[1:] + lst[0:1]

def rotate_rightmost_elements(lst, count):
    part_to_rotate = lst[-count:]
    result = lst[:-count] + rotate_lst(part_to_rotate)
    return result

def max_rotation(number):
    num_list = list(str(number))

    counter = len(num_list)
    while counter > 1:
        num_list = rotate_rightmost_elements(num_list, counter)
        counter -= 1
    
    return int(''.join(num_list))

# Refactor using a `for` loop:

def max_rotation(number):
    num_list = list(str(number))

    for counter in range(len(num_list), 1, -1):
        num_list = rotate_rightmost_elements(num_list, counter)
    
    return int(''.join(num_list))

# Student inspired solution (One function using list methods):

def max_rotation(num):
    num_list = list(str(num))

    for idx in range(len(num_list)):
        num_list.append(num_list.pop(idx))
    
    return int(''.join(num_list))

# Another using slicing (moving window concept?):

def max_rotation(num):
    num_list = str(num)

    for idx in range(len(num_list)):
        num_list = num_list[:idx] + num_list[idx + 1:] + num_list[idx:idx + 1]
    
    return int(num_list)

# Test Cases:
print(max_rotation(735291) == 321579)          # True
print(max_rotation(3) == 3)                    # True
print(max_rotation(35) == 53)                  # True
print(max_rotation(8703529146) == 7321609845)  # True

# Note that the final sequence here is `015`. The leading
# zero gets dropped, though, since we're working with
# an integer.

print(max_rotation(105) == 15)                 # True