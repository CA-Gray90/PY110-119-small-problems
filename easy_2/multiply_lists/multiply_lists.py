def  multiply_list(lst1, lst2):
    # result = []
    # for idx, num in enumerate(lst1):
    #     result.append(num * lst2[idx])
    # return result

    return [num * lst2[idx] for idx, num in enumerate(lst1)]

# LS Solutions:

# Using range() to produce an index number to then get the appropriate values
# to multiply together:

def multiply_list(lst1, lst2):
    # result = []

    # for idx in range(len(lst1)):
    #     result.append(lst1[idx] * lst2[idx])

    # return result

    return [lst1[idx] * lst2[idx] for idx in range(len(lst1))]

# Using the zip() function to produce a sequence of tuples contain an element from
# each argument:

def multiply_list(lst1, lst2):
    # zipped = zip(lst1, lst2)

    # result = []
    # for a, b in  zipped:
    #     result.append(a * b)
    
    # return result

    return [a * b for a, b in zip(lst1, lst2)]

# Test Case:
list1 = [3, 5, 7]
list2 = [9, 10, 11]
print(multiply_list(list1, list2) == [27, 50, 77])  # True