def halvsies(lst):
    if len(lst) % 2 == 0:
        halfway_idx = len(lst) // 2
    else: 
        halfway_idx = (len(lst) // 2) + 1
    
    first_half = lst[0:halfway_idx]
    second_half = lst[halfway_idx:]

    return [first_half, second_half]

# Refactored:

def halvsies(lst):
    length = len(lst)
    halfway_idx = length // 2 if length % 2 == 0 else (length // 2) + 1

    return [lst[0:halfway_idx], lst[halfway_idx:]]


# All of these examples should print True
print(halvsies([1, 2, 3, 4]) == [[1, 2], [3, 4]])
print(halvsies([1, 5, 2, 4, 3]) == [[1, 5, 2], [4, 3]])
print(halvsies([5]) == [[5], []])
print(halvsies([]) == [[], []])