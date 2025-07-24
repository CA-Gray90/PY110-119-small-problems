## Problem Statement:
# Write a function that counts the number of occurrences of each element in a
# given list. Once counted, print each element alongside the number of occurrences.
# Consider the words case sensitive e.g. ("suv" != "SUV").

# PCODE:
# 1. Create an empty dict whos key will be an element in the given lst and
# value will be its occurance
# 2. LOOP through the given list:
#   - 
#   - FOR each element, check if it exists in the dict, regardless of case.
#   - IF NO: add it to the dictionary as key and value as the count of that words
# occurance, ignoring case
#   - IF YES: assign it the value of that words count (ignoring case
# (Not efficient...)
# 3. Once loop completed, loop through dict and print out the key and value in
# the expected format

# def count_occurrences(lst):
#     ele_count = {}
#     case_ignored_lst = [ele.casefold() for ele in lst]

#     for item in case_ignored_lst:
#         ele_count[item] = ele_count.get(item, 0) + 1

#     print_occurrences(ele_count)

def print_occurrences(occurances):
    for item, count in occurances.items():
        print(f'{item.capitalize()} => {count}')

# Solution using set()...
def count_occurrences(lst):
    ele_count = {}
    case_ignored = [item.casefold() for item in lst]

    for item in set(case_ignored):
        ele_count[item] = case_ignored.count(item)

    print_occurrences(ele_count)

# Test Cases:
vehicles = ['car', 'car', 'truck', 'CAR', 'SUV', 'suv', 'truck',
            'motorcycle', 'motorcycle', 'car', 'truck']

count_occurrences(vehicles)

# Expected output:
# your output sequence may appear in a different sequence
# car => 4
# truck => 3
# SUV => 2
# motorcycle => 2