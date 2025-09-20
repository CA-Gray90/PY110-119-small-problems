def binary_search(sorted_list, item):
    mid_idx = len(sorted_list) // 2
    mid_value = sorted_list[mid_idx]

    if mid_value == item:
        return mid_idx
    
    if len(sorted_list) == 1 and mid_value != item:
        return -1
    
    if mid_value < item:
        item_idx = binary_search(sorted_list[mid_idx + 1:], item)
        return mid_idx + item_idx + 1 if item_idx != -1 else -1
    else:
        item_idx = binary_search(sorted_list[:mid_idx], item)
        return item_idx
    
# None recursive version, using 'star' and 'end' pointers with a while loop
# (similar to LS solution)

def binary_search(lst, item):
    start = 0
    end = len(lst) - 1

    while True:
        mid_idx = start + (end - start) // 2
        if lst[mid_idx] == item:
            return mid_idx

        if lst[mid_idx] > item:
            end = mid_idx - 1
        else:
            start = mid_idx + 1

        if start > end:
            return -1

# All of these examples should print True
businesses = ['Apple Store', 'Bags Galore', 'Bike Store',
              'Donuts R Us', 'Eat a Lot', 'Good Food',
              'Pasta Place', 'Pizzeria', 'Tiki Lounge',
              'Zooper']

print(binary_search(businesses, 'Pizzeria') == 7) #Pizzeria
print(binary_search(businesses, 'Apple Store') == 0)

print(binary_search([1, 5, 7, 11, 23, 65, 89, 102], 77) == -1)
print(binary_search([1, 5, 7, 11, 23, 65, 89, 102], 89) == 6)
print(binary_search([1, 5, 7, 11, 23, 65, 89, 102], 5) == 1)

names = ['Alice', 'Bonnie', 'Kim', 'Pete', 'Rachel', 'Sue',
         'Tyler']
print(binary_search(names, 'Peter') == -1)
print(binary_search(names, 'Tyler') == 6)

phone_book = [
    'Embry',
    'Hanson',
    'Hawkins',
    'John',
    'Lee',
    'Seeli',
    'Smith',
    'Zimmer',
]
print(binary_search(phone_book, 'Gray'))