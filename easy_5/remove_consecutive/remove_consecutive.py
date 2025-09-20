def unique_sequence(lst):
    result = [lst[0]]

    for num in lst[1:]:
        if num != result[-1]:
            result.append(num)
    
    return result

def unique_sequence(lst):
    # result = []

    # for idx, num in enumerate(lst):
    #     if idx == len(lst) - 1 or num != lst[idx + 1]:
    #         result.append(num)
    
    # return result

    return [num for idx, num in enumerate(lst)
            if idx == len(lst) - 1 or num != lst[idx + 1]]

# Test Cases:
original = [1, 1, 2, 6, 6, 6, 5, 5, 3, 3, 3, 4, 4]
expected = [1, 2, 6, 5, 3, 4]
print(unique_sequence(original) == expected)      # True