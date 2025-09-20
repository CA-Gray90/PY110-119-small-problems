'''
P:
Create a function that takes a string argument and returns a copy of the string
with every second character in every third word converted to uppercase.
Other characters should remain the same.

i:
- a string
o:
- copy of string

RULES:
ex:
- returned string has every 2nd char in every 3rd word converted to uppercase
- all other chars must maintain original case

im:
- words separated by single whitespace
- 3rd words with less than 2 letters remain unchanged

qs:
- not worrying about incorrect input, empty strings etc

E:
input: 'Lorem Ipsum is simply dummy text of the printing world'
output: 'Lorem Ipsum iS simply dummy tExT of the pRiNtInG world'

D:
List of words to work with and apply the rules to

Notes:

A:
- Get a list of the words (sperated by whitespace) from the input string
- iterate throughthe words
- for every third word, replace the word with a new word with every other character
uppercased
    - iterate through the characters of word

- join the list back into a string
- return the new string
'''
def alternate_case(word):
    # char_list = []

    # for idx in range(len(word)):
    #     if idx % 2 != 0:
    #         char_list.append(word[idx].upper())
    #     else:
    #         char_list.append(word[idx])
    
    char_list = [word[idx].upper() if idx % 2 != 0 else word[idx] 
                 for idx in range(len(word))]
    
    return ''.join(char_list)


def to_weird_case(text):
    words = text.split()
    # changed_words = []

    # for idx, word in enumerate(words, 1):
    #     if idx % 3 == 0:
    #         changed_words.append(alternate_case(word))
    #     else:
    #         changed_words.append(word)
    
    changed_words = [alternate_case(word) if idx % 3 == 0 else word
                     for idx, word in enumerate(words, 1)]
    
    return ' '.join(changed_words)

original = 'Lorem Ipsum is simply dummy text of the printing world'
expected = 'Lorem Ipsum iS simply dummy tExT of the pRiNtInG world'
print(to_weird_case(original) == expected)

original = 'It is a long established fact that a reader will be distracted'
expected = 'It is a long established fAcT that a rEaDeR will be dIsTrAcTeD'
print(to_weird_case(original) == expected)

print(to_weird_case('aaA bB c') == 'aaA bB c')

original = "Mary Poppins' favorite word is supercalifragilisticexpialidocious"
expected = "Mary Poppins' fAvOrItE word is sUpErCaLiFrAgIlIsTiCeXpIaLiDoCiOuS"
print(to_weird_case(original) == expected)

# The above tests should each print `True`.