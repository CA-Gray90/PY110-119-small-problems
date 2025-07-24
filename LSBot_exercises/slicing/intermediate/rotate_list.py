# Difficulty intermediate
# Problem:
# Create a function that rotates elements in a list by a given number of positions.
# Positive values rotate right, negative values rotate left
# Returns a new list

def rotate_list(lst, positions):
    return lst[-positions:] + lst[0:-positions]

# Test cases
print(rotate_list([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3])
print(rotate_list([1, 2, 3, 4, 5], -1) == [2, 3, 4, 5, 1])
print(rotate_list(['a', 'b', 'c'], 3) == ['a', 'b', 'c'])
print(rotate_list([1, 2, 3], 0) == [1, 2, 3])
print(rotate_list([], 2) == [])