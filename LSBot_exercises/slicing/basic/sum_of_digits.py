# Problem Statement:
# For each number in the input list, create a new list whose elements are made up of the sum of the digits
# from the corresponding numbers in the input list

# Input: List of numbers

# Outputs: List of integers (sum of digits from input list)

# Examples:

# PCODE:
# Create a new list
# - LOOP: for each number in input list:
#       - Convert to list of str numbers
#       - Get a result by adding together the two numbers
#       - append this result to the new list
#  return the new list

def sum_of_digits(numbers):
    result = []
    for num in numbers:
        str_nums = [int(d) for d in str(num)]
        result.append(sum(str_nums))
    return result

def sum_of_digits(numbers):
    return [sum([int(d) for d in str(num)])
            for num in numbers]

# Test cases
print(sum_of_digits([12, 34, 5]) == [3, 7, 5])
print(sum_of_digits([937, 4, 2]) == [19, 4, 2])
print(sum_of_digits([]) == [])
print(sum_of_digits([10, 20, 30, 40]) == [1, 2, 3, 4])