# Write another function that returns True if the string passed as an argument
# is a palindrome, or False otherwise. This time, however, your function should
# be case-insensitive, and should ignore all non-alphanumeric characters.

def is_real_palindrome(s):
    clean_string = ''.join(char for char in s.casefold() if char.isalnum())

    return clean_string == clean_string[::-1]

# PCODE
# get a casefolded string using .casefold()
# use a LOOP to remove all whitespace and special characters:
# initialize a result string to build.
# FOR char in string:
    # if char is .alnum(), then add it to result string, else ignore it.

# return result of comparing result string with reversed result string

print(is_real_palindrome('madam') == True)           # True
print(is_real_palindrome('356653') == True)          # True
print(is_real_palindrome('356635') == False)         # True
print(is_real_palindrome('356a653') == True)         # True
print(is_real_palindrome('123ab321') == False)       # True

# case doesn't matter
print(is_real_palindrome('Madam') == True)           # True

# only alphanumerics matter
print(is_real_palindrome("Madam, I'm Adam") == True) # True