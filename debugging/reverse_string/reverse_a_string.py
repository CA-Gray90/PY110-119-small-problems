# import pdb
# def reverse_string(string): # hello
#     rev_string = ''
#     for char in string: # char -> l
#         rev_string = char + rev_string # -> 'l' + 'eh'

#     return rev_string

# print(reverse_string("hello") == "olleh")

# Intent: Reverse a string passed in as argument

# Line by line:
# 1 - function def 'reverse_string', 1 arg, param name: 'string'
# 2 - for loop: iterate through string
# 3 - assign 'string' to value of 'char' concatenated to 'string'

# 5 - Once loop completes, return value of string

# Outputs:
# As is: False, return value of reverse_string will be: hhhhhhhhhh.....hello infinite loop

# Main bug:
# Line 4, attempting to mutate a string which is immutable. We don't change value of string, we reassign it to reference a new object.
# Assumption that characters are being removed from string

# Solution:
# initialize a new string before the loop, then build up this new string starting with an empty string and prepending the characters from the original string to it.
# output now: 'olleh'

# Concepts:
# Variable scope - 'string' is associated with a value and is immutable. building upon the value that string already has.  
# immutability of strings

# original problem:
def reverse_string(string):
    count = 0
    for char in string:
        print(string)
        string.append(char)
        count += 1
        if count > 20:
            break

    return string

print(reverse_string([1, 2, 3]))