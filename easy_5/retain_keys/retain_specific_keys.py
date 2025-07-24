'''
Problem:
Given a dictionary and a list of keys, produce a new dictionary that only contains the key/value pairs for the specified keys.

I:
- dict, list of keys
O:
- new dict

RULES:
Ex:
- new dict must only contain key/val pairs as specified by list of keys
Im:
- cant mutate original dict
- all keys in list are in dict

Qs:
- all keys in list are in dict?

Examples:

D/S:
- List manipulatino
- Dict maniplutaion

Notes:
- dict comprehension?
- use an if condition to only get key/v pairs that exist in list?

A:
1. Iterate through list of keys
2. for each key in list, get the key/value pair from the original dict
3. Put this key/val pair into a new dict
4. Return the new dict
'''

def keep_keys(d, list_of_keys):
    return {key : value for key, value in d.items()
            if key in list_of_keys}

# Test Cases:
input_dict = {
    'red': 1,
    'green': 2,
    'blue': 3,
    'yellow': 4,
}

keys = ['red', 'blue']
expected_dict = {'red': 1, 'blue': 3}
print(keep_keys(input_dict, keys) == expected_dict) # True