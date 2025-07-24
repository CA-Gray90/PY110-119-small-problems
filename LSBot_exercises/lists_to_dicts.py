# Write a function that takes two lists of equal length and returns a
# dictionary where elements from the first list are keys and corresponding
# elements from the second list are values.

def lists_to_dict(keys, values):
    # zipped = zip(keys, values)
    # result = {}

    # for a, b in zipped:
    #     result[a] = b
    
    # return result

    return {a : b for a, b in zip(keys, values)}

# Example:
print(lists_to_dict(['a', 'b', 'c'], [1, 2, 3]) == {'a': 1, 'b': 2, 'c': 3})  # True