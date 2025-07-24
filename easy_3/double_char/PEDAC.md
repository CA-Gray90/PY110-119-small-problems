#### PEDAC - Double Char pt1
# P
Problem Statement:
Write a function that takes a string, doubles every character in the string, then returns the result as a new string.

Input: 
- a string

Outputs:
- a string with every char of input string doubled

RULES:
- return a new string
- Spaces are also doubled
- empty str returns empty str

# E
print(repeater('Hello') == "HHeelllloo")              # True
print(repeater('Good job!') == "GGoooodd  jjoobb!!")  # True
print(repeater('') == "")                             # True

# D
list of chars

# A 
.split()
.join()
comprehension?

# C

## Part 2:
# P
Write a function that takes a string, doubles every consonant in the string, and
returns the result as a new string. The function should not double vowels ('a','e','i','o','u'), digits, punctuation, or whitespace.

You may assume that only ASCII characters will be included in the argument.

Must ignore case.

# E
# All of these examples should print True
print(double_consonants('String') == "SSttrrinngg")
print(double_consonants('Hello-World!') == "HHellllo-WWorrlldd!")
print(double_consonants('July 4th') == "JJullyy 4tthh")
print(double_consonants('') == "")

# D

# A
1. SET a constant of all vowels as string 'aeiou'
1. INitialize empty list `char_list`
2. LOOP: for character in string
    - IF the character (lowered) is not in vowels and is an ascii character (.isascii()): # ASCII chars include punctuation. isalpha() is more appropriate
        - SET a var = char * 2
        - append the var to `char_list`
    - ELSE:
        - append char as is to `char_list`
3. convert list to string, return it