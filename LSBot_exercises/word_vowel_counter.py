# Given a list of sentences, write a function that uses a single list comprehension 
# to extract all vowels (a, e, i, o, u) from words that contain at least 3 characters.
# The function should return a list of all qualifying vowels found across all sentences.


'''
Problem:
I: List of sentences, i.e List of strings containing 'words' sep by spaces

O: List of all vowels found across all sentences

RULES:
Ex: 
- Must use a single comprehension
- Vowels extracted from words at least 3 chars long
- Return a list
- Given a list of 'sentences'

Im:
- Sentences are strings made up of words which are seperated by a single space
- According to test cases we dont worry about specailc chars

Qs:
- special chars?
- commas, hypens etc, not worrying about it
- empty list? / no list?
- vowels from same word are still appear separately in the result list
- Ignore case?

Examples:
I: [
    "The quick brown fox",
    "jumps over the lazy dog",
    "Python is awesome"
]
O: [e, u, i, o, o, u, o, e... ] -> 'is' won't pass the rules

D/S:
- Lists, constant of vowels

Notes:
- define our vowels 'aeiou' 
- ignore case, put char/vowel in as is
- loop within a loop, within another loop (characters in each word)
- work with explicit for loops first then refactor into required comprehension with selection (>= 3 char words)

- .split()
- list methods .append()
- word >= 3

A:
- Iterate through list of sentences
- Get the first sentence
- Get all the words of this sentence and iterate through the words
- For each word in this sentence:
    - if the word is >= 3 characters long, get all the vowels and append them to a list
- Get the next sentence
- repeat steps 2 - 5 till we've gone through all the sentences in list of sentences
'''

VOWELS = set('aeiou')

def extract_vowels(list_of_sentences):
    # vowels_list = []

    # for sentence in list_of_sentences:
    #     for word in sentence.split():
    #         if len(word) >= 3:
    #             for char in word:
    #                 if char in VOWELS:
    #                     vowels_list.append(char)
    
    # return vowels_list

    return [char for sentence in list_of_sentences
            for word in sentence.split()
            if len(word) >= 3
            for char in word
            if char in VOWELS]


# Test cases
sentences1 = [
    "The quick brown fox",
    "jumps over the lazy dog",
    "Python is awesome"
]

sentences2 = [
    "I am",
    "learning comprehensions today",
    "This is fun"
]

print(extract_vowels(sentences1) == ['e', 'u', 'i', 'o', 'o', 'u', 'o', 'e', 'e', 'a', 'o', 'o', 'a', 'e', 'o', 'e'])
# Expected: ['e', 'u', 'i', 'o', 'o', 'u', 'o', 'e', 'e', 'a', 'o', 'o', 'a', 'e', 'o', 'e']

print(extract_vowels(sentences2) == ['e', 'a', 'i', 'o', 'e', 'e', 'i', 'o', 'o', 'a', 'i', 'u'])
# Expected: ['e', 'a', 'i', 'o', 'e', 'e', 'i', 'o', 'o', 'a', 'i', 'u']