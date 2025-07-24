# Problem Statement:
# Write a function that takes a list as an argument and reverses its elements, in place.
# - Mutating
# - Cannot use .reverse method, or slicing ([::-1])

# PCODE: [1, 2, 3, 4]
# 1. Take the last element, place it at index 0 [4, 1, 2, 3]
# 2. Take the last element, place it at index 1 [4, 3, 1, 2]
# 3. Take the last element, place it at index 2 [4, 3, 2, 1]
# 4. Repeat pattern until all elements have been moved (or for len(lst) - 1 times)
# 

def reverse_list(lst):
    index = 0

    while index <= len(lst) - 1:
        lst.insert(index, lst.pop())
        index += 1
    
    return lst

# Another students solution (very similar to mine, but making use of a for loop
# to get the idx and iterate the correct number of times):

def reverse_list(lst):
    for idx in range(len(lst)):
        lst.insert(idx, lst.pop())
    
    return lst

# Test Cases:
list1 = [1, 2, 3, 4]
result = reverse_list(list1)
print(result == [4, 3, 2, 1])               # True
print(list1 is result)                      # True

list2 = ["a", "b", "c", "d", "e"]
result2 = reverse_list(list2)
print(result2 == ['e', 'd', 'c', 'b', 'a']) # True
print(list2 is result2)                     # True

list3 = ["abc"]
result3 = reverse_list(list3)
print(result3 == ['abc'])                   # True
print(list3 is result3)                     # True

list4 = []
result4 = reverse_list(list4)
print(result4 == [])                        # True
print(list4 is result4)                     # True