def running_total(lst):
    running_totals_list = []
    running_total = 0

    for num in lst:
        running_total += num
        running_totals_list.append(running_total)
    
    return running_totals_list

# Alternate solution using indexes and slicing:

def running_total(lst):
    result = []

    for index in range(len(lst)):
        result.append(sum(lst[:index + 1]))

    return result

    # return [sum(lst[:index + 1]) for index in range(len(lst))]

# Test cases:
print(running_total([2, 5, 13]) == [2, 7, 20])    # True
print(running_total([14, 11, 7, 15, 20])
      == [14, 25, 32, 47, 67])                    # True
print(running_total([3]) == [3])                  # True
print(running_total([]) == [])                    # True