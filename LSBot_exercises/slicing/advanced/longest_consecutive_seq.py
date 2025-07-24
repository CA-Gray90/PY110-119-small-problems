# Create a function that takes a list of integers and returns the length of the
# longest consecutive elements sequence. The sequence doesn't need to be sorted.

# Input: list of integers
# Output: Integer representing length of longest consecutive elements in arg list

# PCODE:
# Use a set to get rid of duplicates, then convert back to a list?
# Use a counter to count consecutive elements initialized to 0
# Iterate through list:
# - If first ele + 1 exists in list, incremenet counter:
        # if ele + 2 exists, incremenet counter and so on
# - Else move on to next element

def longest_consecutive(arr):
    arr = list(set(arr))

    max_consecutive_numbers = 0

    for num in arr:
        consecutive_count = 1
        while True:
            if num + consecutive_count in arr:
                consecutive_count += 1
            else:
                break

        if consecutive_count > max_consecutive_numbers:
            max_consecutive_numbers = consecutive_count

    return max_consecutive_numbers

# More optimized approach, checks first if the num is the start of a sequence. Better while loop:

def longest_consecutive(arr):
    set_arr = set(arr)

    max_count = 0

    for num in set_arr:
        if (num - 1) not in set_arr:
            consecutive_count = 1
            while num + consecutive_count in set_arr:
                consecutive_count += 1

            if consecutive_count > max_count:
                max_count = consecutive_count

    return max_count

# Test cases
print(longest_consecutive([100, 4, 200, 1, 3, 2]) == 4) # The sequence is [1, 2, 3, 4]
print(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 9, 1]) == 10)
print(longest_consecutive([]) == 0)
print(longest_consecutive([1, 1, 2, 2, 3, 3]) == 3)