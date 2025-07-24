def interleave(lst1, lst2):
    result = []
    for idx, ele in enumerate(lst1):
        result.extend([ele, lst2[idx]])
    
    return result

# Further exploration using zip():
def interleave(lst1, lst2):
    return [ele for tup in zip(lst1, lst2) for ele in tup]

# Test case:
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
expected = [1, "a", 2, "b", 3, "c"]
print(interleave(list1, list2) == expected)      # True