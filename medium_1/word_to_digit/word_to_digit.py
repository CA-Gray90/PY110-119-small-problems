import string

WORD_NUM_DICT = {
    'zero' : '0',
    'one' : '1',
    'two' : '2',
    'three' : '3',
    'four' : '4',
    'five' : '5',
    'six' : '6',
    'seven' : '7',
    'eight' : '8',
    'nine' : '9'
}

# My solution converts the string to a list of words, then mutates that list as we 
# iterate through it.

def word_to_digit(msg):
    word_list = msg.split()

    for idx, word in enumerate(word_list):
        if word in WORD_NUM_DICT:
            word_list[idx] = WORD_NUM_DICT[word]
    
    return ' '.join(word_list)

# LS solution using .get('key', default value)
# .get() is a method that will return the value of the key that we pass as first argument
# if it exists in the dictionary, else it returns None. We can specify the default return value
# by passing a second argument to .get()

def word_to_digit(msg):
    word_list = msg.split()
    converted_words = [WORD_NUM_DICT.get(word, word) for word in word_list]

    return ' '.join(converted_words)

# Further exploration:
def remove_punctuation(word):
    return word.strip(string.punctuation)

def word_to_digit(msg):
    word_list = msg.split()

    for idx, word in enumerate(word_list):
        cleaned_word = remove_punctuation(word)
        if cleaned_word in WORD_NUM_DICT:
            word_list[idx] = WORD_NUM_DICT[cleaned_word] + word[len(cleaned_word):]
    
    return ' '.join(word_list)

# Test Cases:
message = 'Please call me at five... uh, five, five, one, two, three, four! Please.'
print(word_to_digit(message) == "Please call me at 5... uh, 5, 5, 1, 2, 3, 4! Please.")
# Should print True