'''
Problem:
Write a function that takes a string as an argument and returns a list that
contains every word from the string, with each word followed by a space and
the word's length. If the argument is an empty string or if no argument is
passed, the function should return an empty list.

I:
- string (of 'words')
O:
- list, with every 'wrod' from string plus its length

RULES:
Ex:
- words are seperated by single whitespace
- must return list
- words in list must contain word + ' ' + words length as digit
- if arg is empty string, or no arg, should return empty list

Im:
- punc or digits in strings are part of word length
    - i.e. 'ain't' -> 5
- must return word as is, no change to case etc

Qs:
- error checking needed? Or cleaning up of string prior to final operation?

Examples:
- 'It ain't easy,' -> ['It 2', 'ain't 5', 'easy, 5']

D/S:
- manipulating a list and populating it with new strings

Notes:
- fstring to interpolate values

A:
1. Get a list of the words seperated by whitespaces
2. iterate through this list of words
3. For wrod, get its length
4. get a new string with the word plus a space and its length as digit
5. Put this new string into a new list
6. Do this for all words
7. return the new list

STEP 3 - helper function?
1. get the word length
2. concatenate the word to its length
3. return the new word

'''

def add_length(word):
    return f'{word} {len(word)}'

def word_lengths(words=''):
    return [add_length(word) for word in words.split()]

# All of these examples should print True
words = 'cow sheep chicken'
expected_result = ['cow 3', 'sheep 5', 'chicken 7']
print(word_lengths(words) == expected_result)        # True

words = 'baseball hot dogs and apple pie'
expected_result = ['baseball 8', 'hot 3', 'dogs 4',
                   'and 3', 'apple 5', 'pie 3']
print(word_lengths(words) == expected_result)        # True

words = "It ain't easy, is it?"
expected_result = ['It 2', "ain't 5", 'easy, 5',
                   'is 2', 'it? 3']
print(word_lengths(words) == expected_result)        # True

big_word = 'Supercalifragilisticexpialidocious'
print(word_lengths(big_word) == [f'{big_word} 34'])  # True

print(word_lengths('') == [])                        # True
print(word_lengths() == [])                          # True