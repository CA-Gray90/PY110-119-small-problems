def multiply_list(lst):
    for item in lst:
        item *= 2

    return lst

print(multiply_list([1, 2, 3]))# == [2, 4, 6])

# Intent: Multiply all the elements of the list by 2

# Line by line:
# 1 function def 'multiply_list'; 1 arg, param name: 'lst'
# 2 `for` loop statement; iterate through `lst`
# 3 - assign 'item' = 'item' * 2 using augmented assignment
# 5 loop completes and we return 'lst'

# Output:
# [1, 2, 3]

# Bug:
# This code does not mutate the list because the assignment on line 3 assigns a new object to 'item', does not mutate the object in `lst`.
# Integers are immutable, thus the agumented assignment creates a new object and assigns it to 'item' without changing the original object referenced by 'item'

# Solution:
# Use indexing to reassign the object at each index of the list to the correct value now referenced by 'item'

def multiply_list(lst):
    for idx, item in enumerate(lst):
        item *= 2
        lst[idx] = item

    return lst

lst = [1, 2, 3]
print(id(lst))

print(multiply_list(lst) == [2, 4, 6]) # True
print(id(lst)) # original list object has been modified

# Another solution using a list comprehension
def multiply_list(lst):
    return [item * 2 for item in lst]

print(multiply_list([1, 2, 3]) == [2, 4, 6])
# Output:
# [2, 4, 6] i.e. True

# Concepts: Immutablility of Integers, new object being returned by augmented assignment and that being assigned to variable 'item'. Variable scope. 