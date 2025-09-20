def sort_list(lst, ascending):
    return sorted(lst) if ascending else sorted(lst, reverse=True)

numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# Sort in ascending order
print(sort_list(numbers, True))
# Expected output: [1, 1, 2, 3, 4, 5, 6, 9]

# Sort in descending order
print(sort_list(numbers, False))
# Expected output: [9, 6, 5, 4, 3, 2, 1, 1]

# Test with an empty list
print(sort_list([], True))
# Expected output: []