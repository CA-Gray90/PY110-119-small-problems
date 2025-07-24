# Building a string of leading substrings to populate a list
def leading_substrings(s):
    sub_str = ''
    substr_list = []

    for char in s:
        sub_str += char
        substr_list.append(sub_str)
    
    return substr_list

# Alternative implementation using an index and slicing
def leading_substrings(s):
    '''
    Using slicing to grab a substring of the string 's'.
    '''
    substr_list = []

    for idx in range(len(s)):
        substr_list.append(s[:idx + 1])
    
    return substr_list

# Refactored version of the above implementation
def leading_substrings(s):
    return [s[:idx + 1] for idx in range(len(s))]

# All of these examples should print True
print(leading_substrings('abc') == ['a', 'ab', 'abc'])
print(leading_substrings('a') == ['a'])
print(leading_substrings('xyzy') == ['x', 'xy', 'xyz', 'xyzy'])