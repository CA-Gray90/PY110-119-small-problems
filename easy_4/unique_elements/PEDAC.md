# PEDAC - Unique Elements - Easy 4
'''
Problem:
From two list arguments, determine the elements that are unique to the first list. The return value should be a set.
I: 
- two lists
O:
- a set containing the unique elements of the first list (i.e not present in the second list)

RULES:
Ex: 
- Must return a set
Im:
Qs:

Examples:

D/S:

Notes:
- coerce to a set
- use difference() to find unique members of first list

A:
- Coerce both lists into sets
- Find the members that are unique to the first set
- return them in a new set

'''
list1 = [3, 6, 9, 12]
list2 = [6, 12, 15, 18]
print(unique_from_first(list1, list2) == {9, 3})