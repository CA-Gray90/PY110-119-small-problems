# PEDAC for running totals Exercise

# P - Problem
Write a function that takes a list of numbers and returns a list with the
same number of elements, but with each element's value being the running
total from the original list.

Input: 
    A list of numbers

Output:
    A list with the same number of elements, but each element being the
    'running total' from the original list.

RULES:
    Explicit: 
        - List returned must have same number of elements
    Implicit:
        - 

Questions: 
    - Are we mutating the list or returning a new one?
    - What is meant by 'running total'?
    - Will lists always contain numbers?

# E - Examples, Test Cases:
Questions answered?
    - 'Running total' means we add each number to the sum of the numbers that precedes it.
    - i.e. [2, 4, 6], running total will be [2, 6, 12]
    - 2 + nothing = 2 (running_total) --> [2]
    - running_total (2) + 4 = 6       --> [2, 6]
    - running_total (6) + 6 = 12      --> [2, 6, 12]

    - Returning a new list
    - Yes. Lists will always contain numbers.

# D - Data Structure:
Using a list and returning a list. 
May be building a list as we calculate the running totals, then returning that list we built

# - Algorithm:
High Level:
    1. Create an empty list to store the running_totals_list
    2. Set a variable running_total to 0
    3. Iterate through the original list. For each number, calculate the total 
    of the numbers that precede it using running_total and add that to the running list.
    4. Return the running list.

Step 2:
    - LOOP for each number in original list:
        - Add the current number to running_total using concatenation
        - add this number to the running_totals_list using append()

# C - Code