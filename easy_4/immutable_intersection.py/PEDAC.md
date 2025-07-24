# PEDAC - Immutable Intersection - easy 4
## P
Transform two lists into frozen sets and find their common elements.

I:
- two lists
O:
- frozenset() of the common elements of both lists

RULES:
Ex:
- transform the two lists into frozensets
- return a frozenset
- must contain only the common elements between both list

Im:
- 
Qs:

Examples:

D/S:

Notes:
- frozenset({})

A:
1. Coerce both lists into frozensets
2. find the common elements of both frozensets, or the intersection of both
3. return this as a new frozenset

Test Cases:
list1 = [2, 4, 6, 8]
list2 = [1, 3, 5, 7, 8]
expected_result = frozenset({8})
print(intersection(list1, list2) == expected_result) # True