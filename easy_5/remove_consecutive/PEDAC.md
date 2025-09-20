'''
Problem:
Given a sequence of integers, filter out instances where the same value occurs
successively, retaining only the initial occurrence. Return the refined sequence.

I:
- list of integers
O:
- list of integers (consecutive nums reduced to single number)

RULES:
Ex:
- consecutive numbers reduced to single number
Im:
Qs:

Examples:

D/S:

Notes:

A:
1. Initialize a new list containing the first element from original list
2. Iterate through the oroiginal list from the 2nd element
3. Check whether the last element in new list is the same as current in original list
4. If it is not the same:
    - add it to the new list
5. else do nothing and go to next iteration of loop
6. return the new list
'''