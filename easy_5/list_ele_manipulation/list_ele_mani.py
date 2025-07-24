'''
Problem:
Given two lists of integers of the same length, return a new list where each
element is the product of the corresponding elements from the two lists.

I:
- two list of same length containing integers

O:
- new list

RULES:
Ex:
- lists will always be same length
- lists will always contain integers
- product = ele * ele

Im:
- lists will always be same length
Qs:

Examples:
[1, 2, 3]
[4, 5, 6]
==>
[4, 10, 18]

D/S:
working with lists
- retuning a list

Notes:
- elements at each index will be multiplied together to prodce new int to add to list
- use zip?

A:
1. For each element in list 1, get the corresponding element at the same index from list 2
2. multiply these elements together
3. Put the result in a new list
4. Do this for each element in list 1
5. return the new list
'''

def multiply_items(list_1, list_2):
    return [tup[0] * tup[1] for tup in zip(list_1, list_2)]

def multiply_items(list1, list2):
    return [list1[i] * list2[i] for i in range(len(list1))]

# Test case:
list_a = [1, 2, 3]
list_b = [4, 5, 6]
print(multiply_items(list_a, list_b) == [4, 10, 18]) # True