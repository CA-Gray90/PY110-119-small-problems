#### PEDAC - Combining Lists - easy 2
# P:
Problem Statement:
Write a function that takes two lists as arguments and returns a set that
contains the union of the values from the two lists. You may assume that
both arguments will always be lists.

Input: 2 lists
Output: A set that contains the union of the values from the two lists

RULES:
Explicit:
- Function takes 2 arguments that will always be lists
- Must return a set that contains the union (all the unique members from both lists)

Implicit:
- Don't mutate the lists, return a new object
Questions:

# E
print(union([1, 3, 5], [3, 6, 9]) == {1, 3, 5, 6, 9}) # True

- Contains unique elements from both lists

# D
- Lists and set

# A
- Combine the two lists into a single list
    - Concatenate the two lists to return a new list
- Coerce this list into a set
    - use set() to corece list into set
- Return the set
# C