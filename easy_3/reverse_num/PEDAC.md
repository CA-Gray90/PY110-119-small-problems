#### PEDAC - Reverse Number
# P
Problem Statement:
Write a function that takes a positive integer as an argument and returns that number with its digits reversed.

Input:
- positive int

Output:
- number with digits reversed

RULES:
Ex:
- Always get a positive integer as argument
- Return number with digits reversed

Im:
- Return Integer
- If there are 0's at the front of the reversed number, remove them

Qs:
- Return an integer? Or String?
- 

# E
print(reverse_number(12345) == 54321)   # True
print(reverse_number(12213) == 31221)   # True
print(reverse_number(456) == 654)       # True
print(reverse_number(1) == 1)           # True
print(reverse_number(12000) == 21)      # True

# D

# A
1. Coerce the integer into a string
2. Reverse the string
3. Coerce the string back into an integer
4. Return the integer

# C