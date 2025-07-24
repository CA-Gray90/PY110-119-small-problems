# data_set = {1, 2, 3, 4, 5}

# for item in data_set:
#     if item % 2 == 0:
#         data_set.remove(item)

'''
Intent:
- We want to iterate through a set and remove any members (numbers) that are even (divisible by 2)

Line by line:
1. Define a var data_set and assign it to a set with numbers
3. A `for` loop that attempts to iterate through the var `data_set` -> Error 

Output as is:
-> Throws an Error (Datatype?) since we are attempting to iterate through a unordered
sequence.

-> Actually throws an RunTimeError as set changes size as we iterate through it

Intended output:
-> data_set == {1, 3, 5}

Bug:
-> Attempting to iterate through an unordered sequence. 

Solution Algorithm:
Create a list wuth the same members as set. Iterate through these list elements.
If the list element is even, then remove the same value from the set.

Solution Code:
'''

data_set = {1, 2, 3, 4, 5}
data_list = list(data_set)

for item in data_list:
    if item % 2 == 0:
        data_set.remove(item)

print(data_set)