#### PEDAC - Combining two lists - *easy2*

# P
Problem Statement:
Write a function that combines two lists passed as arguments and returns a new
list that contains all elements from both list arguments, with each element
taken in alternation.

Input:
- Two non-empty lists with equal number of elements

Output:
- New list containing all elements from both lists

RULES:
Explicit: 
- Two lists passed as arguments, always same length, non-empty
- Returns a new list
- New list contains all elements from two lists with each element taken in alternation

Implicit:
- Don't mutate the arguments
- Element from the first argument appears first in the new list

Questions:

# E
Examples:

list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
expected = [1, "a", 2, "b", 3, "c"]
print(interleave(list1, list2) == expected)      # True

# Data Structure:
- List

# Algorithm:
1. SET a new empty list - `result`
2. Take the first element of the first argument, append it to `result`
3. Take the first element of the 2nd argument, append it to `result`
4. Take the next element from the first argument, append it to `result` 
5. Take the next element from the 2nd argument, append it to `result`
6. Repeat steps 4 and 5 until we reach the end of the lists
7. Return `result`

Detailed Algorithm:
1. SET a new empty list - `result`
2. SET an index var to `0`
3. LOOP for each element in the first list:
    - 1. Take the element at index `0` of arg 1, append it to `result`
    - 2. Take the element at index `0` of arg 2, append it to `result`
    - 3. Incremenet index by +1
    - 4. Repeat until looped through all elements of first list
4. Return `result`

use enumerate? `idx` and `element`