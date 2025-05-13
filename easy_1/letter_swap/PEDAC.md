## PEDAC - Letter Swap

# P 
Problem Statement:
Given a string of words separated by spaces, write a function that swaps the
first and last letters of every word.

Inputs:
    - string of space seperated words
Outputs:
    - new string with every first and last letter of each word swapped

RULES:
Explicit:
    - Every word contains at least 1 letter
    - String will always contain at least one word
    - No leading, trailing or repeated spaces
    - Each string contains nothing but words and spaces

Implicit:
    - Keep original case

Questions:

# E
- Keep original case of characters
- Single letter strings must return single letter string (unchanged)
- Assuming new string return in ALL cases

Examples:
print(swap('Oh what a wonderful day it is')
      == "hO thaw a londerfuw yad ti si")  # True
print(swap('Abcde') == "ebcdA")            # True
print(swap('a') == "a")                    # True

# D - Data Structure
- string
- possiblity of using a list to contain each word?

# A - Algorithm
- 1. Seperate out each word in the string into a list
- 2. Swap the first letter and last letter of each word
- 3. Build a new string to return, concatenating each swapped letter word to it
as we work on them
- 4. Return the new string

STEP 2: SUBROUTINE - swap letters of word
- Intialize an empty string to build the new word
- with each original word, take the last letter, concatenate it to the empty string
- concatenate the middle characters (if any)
- take the first letter of the original string and concatenate it to the end of 
the new string

NOTES: Must test treatment of 1 letter and 2 letter words

# C