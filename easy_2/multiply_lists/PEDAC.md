#### PEDAC - Multiply Lists *easy2*

# P:
Problem Statement:
Write a function that takes two list arguments, each containing a list of
numbers, and returns a new list that contains the product of each pair of
numbers from the arguments that have the same index. You may assume that the
arguments contain the same number of elements.

Inputs:
- Two lists containing an equal number of numbers

Output:
- A list containing the product of each pair of numbers from the argument lists
that have the same index
- i.e. [1, 2, 3] and [2, 3, 4]
    index 0: 1 * 2 = 2
    index 1: 2 * 3 = 6
    index 2: 3 * 4 = 12

    result = [2, 6, 12]

RULES:
Explicit:
- Two lists contain numbers, both equal length
- Return a new list of numbers
- Multiply the numbers at the same index for the result

Implicit:
- Lists will contain integers only?
- Lists will always contain numbers?

# E:
- e.g: [1, 2, 3] and [2, 3, 4]
    index 0: 1 * 2 = 2
    index 1: 2 * 3 = 6
    index 2: 3 * 4 = 12

    result = [2, 6, 12]

# Test Case:
list1 = [3, 5, 7]
list2 = [9, 10, 11]
print(multiply_list(list1, list2) == [27, 50, 77])  # True


# D:
Lists

# A:
1. SET a variable `index` to 0
2. LOOP through the elements of one of the list arguments:
    - Take the current element, multiply it by the element at index 0 of the
    other list.
    - Put the result into a new list
    - increment `index` by 1
3. Return the result

# C