VOWELS = 'aeiou'

# Initial solution:

# def double_consonants(s):
#     result = []
#     for char in s:
#         if char.isalpha() and char.lower() not in VOWELS:
#             result.append(char * 2)
#         else:
#             result.append(char)
    
#     return ''.join(result)

# Another solution using a helper function to return a boolean whether a char is
# a consonant or not:

def is_consonant(char):
    return char.lower() not in VOWELS and char.isalpha()

def double_consonants(s):
    return ''.join([char * 2 if is_consonant(char) else char for char in s])

# Test Cases:
# All of these examples should print True
print(double_consonants('String') == "SSttrrinngg")
print(double_consonants('Hello-World!') == "HHellllo-WWorrlldd!")
print(double_consonants('July 4th') == "JJullyy 4tthh")
print(double_consonants('') == "")