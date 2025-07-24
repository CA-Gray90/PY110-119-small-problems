def unique_from_first(list1, list2):
    set1, set2 = set(list1), set(list2)

    return set1.difference(set2) # set difference operation. Returns new set of elements unique to set 1 and not present in set 2

# Test Cases:
list1 = [3, 6, 9, 12]
list2 = [6, 12, 15, 18]
print(unique_from_first(list1, list2) == {9, 3})