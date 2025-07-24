'''
Problem:
Write a function that takes a list of strings and returns a list of the same
string values, but with all vowels (a, e, i, o, u) removed.

I:
- list of strings
O:
- list of strings (vowels removed)

RULES:
Ex:
- vowels: a, e, i, o, u

Im:
- vowels are removed, not replaced with anything:
    - hello == hll

- ignore case, i.e. remove vowels regardless of case
- 'aeiou' == ''

Qs:
- digits, punc?
- looks like no digits or punc

Examples:
['asbsjd', 'sdjnj', 'ASHFf'] -> ['sbsjd', 'sdjnj', 'SHFf']

D/S:
working with lists

Notes:
- casefold()
- 2 for loops?

A:
1. Iterate through list of strings
2. for each string in the list, iterate through list of chars
3. For each char, check whether it is a vowel, ignoring case
4. If it is, remove the vowel
5. Place the string into a new list after modification
6. Once we have gone through all the strings in the oriinal list, return the new list
'''
VOWELS = 'aeiou'

def remove_vowels(l):
    result = []

    for string in l:
        clean_str = string
        for char in string:
            if char.casefold() in VOWELS:
                clean_str = clean_str.replace(char, '')
    
        result.append(clean_str)

    return result

def remove_vowels(l):
    result = []

    for string in l:
        clean_str = ''
        for char in string:
            if char.casefold() not in VOWELS:
                clean_str += char

        result.append(clean_str)
    
    return result

def remove_vowels(l):
    result = []

    for s in l:
        result.append(''.join([char for char in s
                               if char.casefold() not in VOWELS]))
    
    return result

def remove_vowels(l):
    return [''.join([c for c in s if c.casefold() not in VOWELS])
            for s in l]

# All of these examples should print True
original = ['abcdefghijklmnopqrstuvwxyz']
expected = ['bcdfghjklmnpqrstvwxyz']
print(remove_vowels(original) == expected)        # True

original = ['green', 'YELLOW', 'black', 'white']
expected = ['grn', 'YLLW', 'blck', 'wht']
print(remove_vowels(original) == expected)        # True

original = ['ABC', 'AEIOU', 'XYZ']
expected = ['BC', '', 'XYZ']
print(remove_vowels(original) == expected)        # True