def swap_consecutive_values(idx, lst):
    lst[idx], lst[idx + 1] = lst[idx + 1], lst[idx]

def bubble_sort(lst):
    while True:
        swap_count = 0
        for idx in range(len(lst) - 1):
            if lst[idx] > lst[idx + 1]:
                swap_consecutive_values(idx, lst)
                swap_count += 1 
        if swap_count == 0:
            break
      
# Test Cases:
lst1 = [5, 3]
bubble_sort(lst1)
print(lst1 == [3, 5])                   # True

lst2 = [6, 2, 7, 1, 4, 3, 9]
bubble_sort(lst2)
print(lst2 == [1, 2, 3, 4, 6, 7, 9])          # True

lst3 = ['Sue', 'Pete', 'Alice', 'Tyler', 'Rachel',
        'Kim', 'Bonnie']
bubble_sort(lst3)

expected = ["Alice", "Bonnie", "Kim", "Pete",
            "Rachel", "Sue", "Tyler"]
print(lst3 == expected)                 # True