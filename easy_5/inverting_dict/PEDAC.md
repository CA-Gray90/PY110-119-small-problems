# P
Given a dictionary where both keys and values are unique, invert this dictionary
so that its keys become values and its values become keys.

I:
- A dict with unique keys and values
O:
- A dict with keys and values inverted

RULES:
Ex: 
- Return a new dict
- Invert keys and values, both of which must be unique
-
Im:
- Empty dict?
- return new dict
- what if values are not unique?

# E
Example:

print(invert_dict({
          'apple': 'fruit',
          'broccoli': 'vegetable',
          'salmon': 'fish',
      }) == {
          'fruit': 'apple',
          'vegetable': 'broccoli',
          'fish': 'salmon',
      })  # True

# D
- 2 Lists, values and keys
- new dict

# A 
1. Get a list of the keys in the dict
2. Get a list of the values
3. Use these two lists to create a new dict with the keys and values inverted
4. Return new dict

# Code!