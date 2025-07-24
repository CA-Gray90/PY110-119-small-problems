# PEDAC - Word to Digit - Medium 1
## P
Problem Statement:
Write a function that takes a string as an argument and returns that string with
every occurrence of a "number word" -- 'zero', 'one', 'two', 'three', 'four',
'five', 'six', 'seven', 'eight', 'nine' -- converted to its corresponding digit character.

Inputs:
- string (of words?)

Outputs:
- new string with every number word converted to its corresponding digit

RULES:
Explicit:
- Return new string
- convert number words from 0 - 9 only
- Dont change any other words

Implicit:
- Input string will be a sentence or string with words seperated by whitespace
- return new string

## E
message = 'Please call me at five five five one two three four'
print(word_to_digit(message) == "Please call me at 5 5 5 1 2 3 4")
Should print True

## D
- List of 'words', conv back to string
- dict of values 0 - 9, keys 'one' to 'nine'

## A
1. Split the input string into a list of 'words'
2. If the word appears in the dict, swap it for the value associated with that key
3. Join the list together into a new string, return that string