# Intent: Check whether a key exists in a dictionary and returns its value

def get_key_value(my_dict, key):
    if my_dict[key]:
        return my_dict[key]
    else:
        return None
    
# print(get_key_value({"a" : 1}, "b"))

# Line by line:
# 3 - Function def, two args with param names; 'my_dict', 'key'
# 4 - Checks whether my_dict[key] (value associated with `key`) is truthy or falsy. 
# 5 - If my_dict[key] is truthy, returns my_dict[key]
# 7 - Else it will return None
# 9 - Print out the return value of a call to get_key_value()

# Outputs as is:
# Raise a KeyError > line 3 > "b" does not exist in the dict passed as first arg. [CORRECT]

# Bug:
# Bug lies on line 4, attempting to get the value of a key that does not exist in the dictionary

# Solution:
# Should check whether the key exists before attempting to get the value.

# Potential solution:
def get_key_value(my_dict, key):
    if key in my_dict.keys():
        return my_dict[key]
    return None
    
print(get_key_value({"a" : 1}, "b"))

# Another more concise solution:
def get_key_value(my_dict, key):
    return my_dict.get(key, None) # First arg of .get() is key, 2nd is default value to return if key does not exist

print(get_key_value({"a" : 1}, "a"))

# Main concepts:
# Using truthiness to check for whether a key exists does not work. Key indexing
# with dictionaries returns the value associated with the key IF the key exits, else
# it returns a KeyError.