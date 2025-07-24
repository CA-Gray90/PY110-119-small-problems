#### PEDAC: Find the Duplicate - easy 2
# P:
Problem statement:
Given an unordered list and the information that exactly one value in the list
occurs twice (every other value occurs exactly once), determine which value
occurs twice. Write a function that finds and returns the duplicate value.

Input: Unordered list
Output: Value that occurs twice in the list

RULES:
Explicit:
- Input list is unordered
- Input list will always have exactly 1 value that occurs twice

Implicit:

Questions:
- Is efficiency a concern? Will using .count() use too many resources?

# E
# These should print true
print(find_dup([1, 5, 3, 1]) == 1) # True
print(find_dup([
                  18,  9, 36, 96, 31, 19, 54, 75, 42, 15,
                  38, 25, 97, 92, 46, 69, 91, 59, 53, 27,
                  14, 61, 90, 81,  8, 63, 95, 99, 30, 65,
                  78, 76, 48, 16, 93, 77, 52, 49, 37, 29,
                  89, 10, 84,  1, 47, 68, 12, 33, 86, 60,
                  41, 44, 83, 35, 94, 73, 98,  3, 64, 82,
                  55, 79, 80, 21, 39, 72, 13, 50,  6, 70,
                  85, 87, 51, 17, 66, 20, 28, 26,  2, 22,
                  40, 23, 71, 62, 73, 32, 43, 24,  4, 56,
                   7, 34, 57, 74, 45, 11, 88, 67,  5, 58,
              ]) == 73)       # True

# D
- Using a set to get the unique elements?
- Using a dict to get a count of each element?

# A 
- 1. SET an empty list that will be populated with the values from the list
- 2. LOOP: Iterate through the list:
    - For each value, check if it is in the empty list already.
    - If the value is not in the list, append it to the empty list
    - If the value IS in the list, return that value

# C 