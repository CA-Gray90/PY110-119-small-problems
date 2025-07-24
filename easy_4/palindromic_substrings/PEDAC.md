# PEDAC - Palindromic Substrings - Easy 4
'''
Problem:
Write a function that returns a list of all palindromic substrings of a string.

I: a string
O: a list of palindromic substrings present in that string

RULES:
Ex:
- palindrome: reads the same forwrads and backwarsd
- maintain order of appearance
- dup substrings included multiple times
- single characters are NOT palindromes
- Case must be taken into account
- Special characters are included in the palindrome
    - i.e -madam- = palidrome

Im:
- a string is a substring of itself

Qs:


Examples:
'madam' -> m, ma, mad, mada, madam, a, ad, ada, adam, d, da, dam, a, am, m
palindrome subs -> ada, madam

D/S:
- lists

Notes:
- Divide labour into seperate functions:
    - leading substrings
    - all substrings
    - then check for palindromes

- palindrome : check against a reversed version

A:
1. Get all the possible substrings of the string argument
2. Check whether the substrings are palidromes
3. If they are then add them to a new list
4. Return this new list

2. check if palidrome, return a Bool (helper func)
- given a substring
- compare the string to a reversed copy of itself
- return whether they are the same or not (boolean)
'''