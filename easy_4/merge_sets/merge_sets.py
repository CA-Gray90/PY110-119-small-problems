# Given two lists, convert them to sets and return a new set which is the union of both sets.

def merge_sets(l1, l2):
    return set(l1) | set(l2)
    # s1, s2 = set(l1), set(l2)
    # return s1.union(s2)

# Test Cases:
list1 = [3, 5, 7, 9]
list2 = [5, 7, 11, 13]
print(merge_sets(list1, list2) == {3, 5, 7, 9, 11, 13})
# Prints True