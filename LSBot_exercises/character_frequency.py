# Create a function that returns a dict containing each character and its
# frequency from a string taken as argument. Ignore spaces.

# Apparently not so efficient, time complexity of O(n^2):
# def character_frequency(string):
#     char_dict = {}

#     for char in string:
#         if char != ' ':
#             char_dict.setdefault(char, string.count(char))
    
#     return char_dict

# def character_frequency(string):
#     return {
#         char : string.count(char) for char in string
#         if char != ' '
#     }

# def character_frequency(string):
#     char_dict = {}

#     for char in string:
#         if char != ' ':
#             char_dict.update({char: string.count(char)})
    
#     return char_dict

# More efficient (time of O(n)
def character_frequency(string):
    char_dict = {}

    for char in string:
        if char != ' ':
            char_dict.setdefault(char, 0)
            char_dict[char] += 1

    return char_dict

# Expected output:
print(character_frequency("hello world"))   
# -> {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}