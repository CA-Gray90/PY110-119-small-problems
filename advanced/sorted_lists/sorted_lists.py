def merge(lst1, lst2):
    all_elements = lst1 + lst2
    sorted_result = []

    while all_elements:
        min_ele = min(all_elements)
        sorted_result.append(min_ele)
        all_elements.remove(min_ele)
    
    return sorted_result

# def merge(lst1, lst2):
#     lst1_cp, lst2_cp = lst1[:], lst2[:]
#     merged_list = []

#     while lst1_cp and lst2_cp:
#         smallest_ele = lst1_cp.pop(0) if lst1_cp[0] <= lst2_cp[0] else lst2_cp.pop(0)
#         merged_list.append(smallest_ele)
    
#     return merged_list + lst1_cp + lst2_cp

# All of these examples should print True
print(merge([1, 5, 9], [2, 6, 8]) == [1, 2, 5, 6, 8, 9])
print(merge([1, 1, 3], [2, 2]) == [1, 1, 2, 2, 3])
print(merge([], [1, 4, 5]) == [1, 4, 5])
print(merge([1, 4, 5], []) == [1, 4, 5])

names1 = ['Alice', 'Kim', 'Pete', 'Sue']
names2 = ['Bonnie', 'Rachel', 'Tyler']
names_expected = ['Alice', 'Bonnie', 'Kim', 'Pete',
                  'Rachel', 'Sue', 'Tyler']
print(merge(names1, names2) == names_expected)

