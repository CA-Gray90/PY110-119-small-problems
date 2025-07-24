# Return a new list with elements in reverse order. 

def reverse_new_list(lst):
    return lst[::-1]

# Test cases
list1 = [1, 2, 3, 4]
print(reverse_new_list(list1) == [4, 3, 2, 1])  # True
print(list1 == [1, 2, 3, 4])  # True - original list unchanged

list2 = ["a", "b", "c", "d", "e"]
print(reverse_new_list(list2) == ['e', 'd', 'c', 'b', 'a'])  # True

list3 = []
print(reverse_new_list(list3) == [])  # True