# Modify the word_sizes function from the previous exercise to exclude
# non-letters when determining word size. For instance, the word size of "it's"
# is 3, not 4.

def word_sizes(string):
    string = ''.join(char for char in string if char.isalpha() or char.isspace())
    word_list = string.split()
    word_count_dict = {}

    for word in word_list:
        word_count_dict.setdefault(len(word), 0)
        word_count_dict[len(word)] += 1

    return word_count_dict

def clean_words(word):
    return ''.join(char for char in word if char.isalpha())

# Second solution after reading review from LSBot:

def word_sizes(string):
    word_list = string.split()
    word_count_dict = {}

    for word in word_list:
        word = clean_words(word)
        word_count_dict.setdefault(len(word), 0)
        word_count_dict[len(word)] += 1

    return word_count_dict

def clean_words(word):
    return ''.join(char for char in word if char.isalpha())

# All of these examples should print True

string = 'Four score and seven.'
print(word_sizes(string) == {4: 1, 5: 2, 3: 1})

string = 'Hey diddle diddle, the cat and the fiddle!'
print(word_sizes(string) == {3: 5, 6: 3})

string = 'Humpty Dumpty sat on a w@ll'
print(word_sizes(string) == {6: 2, 3: 2, 2: 1, 1: 1})

string = "What's up doc?"
print(word_sizes(string) == {5: 1, 2: 1, 3: 1})

print(word_sizes('') == {})

# LS solution seperated out the operation to clean up the words to a help function:

#def remove_non_letters(string):
#     result = ""
#     for char in string:
#         if char.isalpha():
#             result += char

#     return result

# def word_sizes(words):
#     words_list = words.split()
#     counts = {}

#     for word in words_list:
#         clean_word = remove_non_letters(word)

#         clean_word_size = len(clean_word)
#         if clean_word_size == 0:
#             continue

#         if clean_word_size not in counts:
#             counts[clean_word_size] = 0

#         counts[clean_word_size] += 1

#     return counts