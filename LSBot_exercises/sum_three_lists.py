# Problem statement:
# Create a function that takes three lists of numbers and returns a new list
# where each element is the sum of the corresponding elements from all three
# input lists. If the lists are of different lengths, stop after the shortest
# list is exhausted.

def sum_three_lists(list1, list2, list3):
    # result = []

    # zipped = zip(list1, list2, list3)

    # for nums in zipped:
    #     result.append(sum(nums))
    
    # return result

    return [sum(nums) for nums in zip(list1, list2, list3)]

# Examples:
print(sum_three_lists([1, 2, 3], [4, 5, 6], [7, 8, 9]) == [12, 15, 18])  # True
print(sum_three_lists([1, 2, 3, 4], [5, 6], [7, 8, 9]) == [13, 16])  # True