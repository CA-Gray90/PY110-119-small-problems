# PEDAC - Leading Substrings - Easy 4
## P
Write a function that takes a string and returns a list of substrings starting
from the first character of the string argument

Inputs:
- string
Outputs:
- list of substrings

RULES:
Ex:
- Substrings start from the first char of string
- strings will be alphabetic chars only
- Must return a list containing substrings as its elements

Im:
- strings will be alphabetic chars only

## E
All of these examples should print True
print(leading_substrings('abc') == ['a', 'ab', 'abc'])
print(leading_substrings('a') == ['a'])
print(leading_substrings('xyzy') == ['x', 'xy', 'xyz', 'xyzy'])

## D
- building a string var
- populating a list

## A
High level:
- Take the first substring from the string
- Populate a list with that substring
- Take the next substring from the string
- Repeat steps 2 and 3 till all possible substrings exhausted
- Return that list

