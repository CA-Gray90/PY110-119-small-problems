# Use dictionary methods to safely retrieve and update values.
# Count word occurrences across multiple sentences.
# Return a dictionary with words as keys and their counts as values.
# Use the get() method to safely update counts.
# Convert all words to lowercase and remove any punctuation.

def count_word_occurrences(sentences):
    word_counts = {}

    for sentence in sentences:
        word_list = sentence.split()

        for word in word_list:
            word = word.casefold()
            cleaned_words = ''.join(char for char in word if char.isalnum())
            if cleaned_words:
                word_counts[cleaned_words] = word_counts.get(cleaned_words, 0) + 1
    
    return word_counts

# PCODE
# initialize an empty dict
# 1. get words from each sentence in list `sentences`:
# For the above:
# Loop through `sentences`:
    # for each sentence, get a list of words using .split()
    # Assign that to a variable words_list

# 2. Iterate through the word list, and for each word assign the word as key
# to the value of .get(word, 0) + 1
# .get(word, 0) will return the value of word else return 0
# Second loop to iterate through word list to achieve the above

# return the dict

# Example:
sentences = ["Hello world!", "Hello Python?", "Python is fun"]

print(count_word_occurrences(sentences))
# Expected output: {'hello': 2, 'world': 1, 'python': 2, 'is': 1, 'fun': 1}