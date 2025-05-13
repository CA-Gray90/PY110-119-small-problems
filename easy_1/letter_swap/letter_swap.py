'''Problem statement:
    Given a string of words separated by spaces, write a function that swaps
    the first and last letters of every word.
'''

def swap(s):
    return ' '.join(word_letter_swap(word) for word in s.split())
    # letter_swapped_words = []
    # for word in s.split():
    #     letter_swapped_words.append(word_letter_swap(word))
    
    # return ' '.join(letter_swapped_words)

def word_letter_swap(word):
    if len(word) > 1:
        return word[-1] + word[1:-1] + word[0]
    return word

# print(word_letter_swap('Oh'))  # hO
# print(word_letter_swap('what'))    # thaw
# print(word_letter_swap('a')) # a)

# Examples:
print(swap('Oh what a wonderful day it is')
      == "hO thaw a londerfuw yad ti si")  # True
print(swap('Abcde') == "ebcdA")            # True
print(swap('a') == "a")                    # True