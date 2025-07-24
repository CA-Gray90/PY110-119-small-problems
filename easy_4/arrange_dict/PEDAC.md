# PEDAC - Arrange Dictionary - Easy 4
## P
Given a dictionary, return its keys sorted by the values associated with those keys

Inputs - Dict
Ouputs - List of keys, sorted according to thier values

RULES:
Ex:
- Return a list
- takes a dict

Im:
- sort in ascending order

## E
my_dict = {'p': 8, 'q': 2, 'r': 6}
keys = ['q', 'r', 'p']
print(order_by_value(my_dict) == keys)  # True

## D
- Populating a list
- sorting out a dict
- helper function for sort?

## A
High Level
- Sort the dictionary according to the values -> sorted()
- get a list of the keys in this new order -> .keys()
- return that list

## C