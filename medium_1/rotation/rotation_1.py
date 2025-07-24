# def rotate_list(lst):
#     if isinstance(lst, list) and lst:
#         lst_copy = lst[1:] + [lst[0]]
#         return lst_copy
#     return None if lst != [] else []

# def rotate_list(lst):
#     if isinstance(lst, list) and lst:
#         lst_copy = lst.copy()
#         lst_copy.append(lst_copy.pop(0))
#         return lst_copy
#     return None if lst != [] else []

def rotate_list(lst):
    if isinstance(lst, list):
        lst_copy = lst[1:] + lst[0:1]
        return lst_copy
    return None

# Another students Oneliner:
# def rotate_list(lst: list) -> list:
#     """Rotates a list by 1 element from front to back"""
#     return None if not isinstance(lst, list) else lst[1:] + lst[0:1]

# Test Cases:
#### All of these examples should print True

print(rotate_list([7, 3, 5, 2, 9, 1]) == [3, 5, 2, 9, 1, 7])
print(rotate_list(['a', 'b', 'c']) == ['b', 'c', 'a'])
print(rotate_list(['a']) == ['a'])
print(rotate_list([1, 'a', 3, 'c']) == ['a', 3, 'c', 1])
print(rotate_list([{'a': 2}, [1, 2], 3]) == [[1, 2], 3, {'a': 2}])
print(rotate_list([]) == [])

#### return `None` if the argument is not a list
print(rotate_list(None) == None)
print(rotate_list(1) == None)

#### the input list is not mutated
lst = [1, 2, 3, 4]
print(rotate_list(lst) == [2, 3, 4, 1])
print(lst == [1, 2, 3, 4])