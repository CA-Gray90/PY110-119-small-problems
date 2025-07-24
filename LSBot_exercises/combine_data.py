'''
Write a function called combine_data that takes three separate iterables
(a list, tuple, and set) and combines them into a single list using the
unary * operator. Test your function with the following data:
'''

def combine_data(lst, tup, set_data):
    return [*lst, *tup, *set_data]
# Test Cases:
numbers = [1, 2, 3]
letters = ('a', 'b', 'c')
symbols = {'!', '@', '#'}

print(combine_data(numbers, letters, symbols))

# Expected Output​: [1, 2, 3, 'a', 'b', 'c', '!', '@', '#'] (note: set elements may appear in different order)