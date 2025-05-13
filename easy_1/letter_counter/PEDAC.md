## PEDAC for letter counter exercises

# P
Problem Statement:
Write a function that takes a string consisting of zero or more space-separated
words and returns a dictionary that shows the number of words of different sizes.

Words consist of any sequence of non-space characters.

Inputs:
- String of space seperated words, or empty string

Outputs:
- dictionary that shows number of words of different sizes:
    i.e - keys are length of words that exist in that string
        - values are how many words have that length in that string

RULES:
Explicit:
- A word is a sequence of non-space characters
- string may be empty
- Must return a dictionary

Implicit:
- 

Questions:
- Does size refer to how many characters are in the word?
- Will size be represented by int?

# E
All of these examples should print `True`:

string = 'Four score and seven.'
print(word_sizes(string) == {4: 1, 5: 1, 3: 1, 6: 1})

string = 'Hey diddle diddle, the cat and the fiddle!'
print(word_sizes(string) == {3: 5, 6: 1, 7: 2})

string = 'Humpty Dumpty sat on a wall'
print(word_sizes(string) == {6: 2, 3: 1, 2: 1, 1: 1, 4: 1})

string = "What's up doc?"
print(word_sizes(string) == {6: 1, 2: 1, 4: 1})

print(word_sizes('') == {})

Questions answered? 
- 'size' refers to length of word
- Empty string must return empty dict

# D
- Data Structure - Dictionary must be returned. 
- dictionary to set key to word length and value to words of that length
- Perhaps a list to hold all the words
to then iterate through

# A
High Level:
- 1. Initialize an empty dict
- 2. Iterate through the words in the statement
- 3. For each word get the length, excluding any special characters
- 4. create a new key in the dictionary with that number
- 5. Assign the occurance of words of that length in the statement as value to that key
- 6. If the key already exists, just update the values

Step 3:
- use a list comprehension to filter out special characters, but keep spaces
- then use to .split() to get our list of words

- Implementation details: 
    - split statement into list of words using .split()
    - Iterate through this list using a for loop
    - use .get() to set a default value to the key
    - Use a comprehension to ignore special characters?

# C