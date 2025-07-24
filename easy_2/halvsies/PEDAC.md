#### PEDAC - Halvsies - easy 2
# P:
Problem statement:
Write a function that takes a list as an argument and returns a list that
contains two elements, both of which are lists. Put the first half of the
original list elements in the first element of the return value and put the 
second half in the second element. If the original list contains an odd number
of elements, place the middle element in the first half list.

Inputs: List
Outputs: A list with two nested lists. 

RULES:
Explicit:
- Argument is always a single list
- Return a list with two nested lists
- The first list element in the return value contains:
    - First half of the elements in the list passed as argument
    - If the number of elements is odd, this first nested list will contain the 
    middle element
- The second element will contain the second half of the original list

Implicit:
- Maintain the order of the elements when placing them into the result lists
- If given one element, it should be present in the first nested list
Questions:
- Are we working with the top level of a list, treating any nested objects as 
elements?

# E
# All of these examples should print True
print(halvsies([1, 2, 3, 4]) == [[1, 2], [3, 4]])
print(halvsies([1, 5, 2, 4, 3]) == [[1, 5, 2], [4, 3]])
print(halvsies([5]) == [[5], []])
print(halvsies([]) == [[], []])

# D
Two result lists for the first half and for the second half, both of which will
be nested in another list

# A
- 1. SET two empty result lists, `first_half` and `second_half`.
- SET a `halfway_index` variable to 0
- 2. Determine whether the list has an even amount of elements or odd
- 3. If it has an even amount of elements, determine the index of the halfway point
- 4. Place the first half of the elements in the list to `first_half`
- 5. Place the second half of the elements into the list `second_half`
- 6. If original list has odd num of elements:
- 7. Determine the index of the halfway point + middle element
- 7. Place the first half elements into `first_half`
- 8. Place the second half elements into `second_half`
- 9. Nest both result lists into a new list and return it

# C