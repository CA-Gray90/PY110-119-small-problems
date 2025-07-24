# PEDAC - Alphabetical numbers - easy 4

## P
Problem Statement:
Write a function that takes a list of integers between 0 and 19 and returns a
list of those integers sorted based on the English word for each number:

<!-- zero, one, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve,
thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, nineteen -->

Inputs:
- List of integers, integers are between 0 and 19

Outputs:
- New list of same integers, sorted based on thier corresponding english word

RULES:
Explicit:
- Must return a new list
- Only ints between 0 and 19
- sort according to english word alphabetically / lexicographical comparison

Implicit:
- sort in ascending order

## E
Test cases:
input_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9,
              10, 11, 12, 13, 14, 15, 16, 17, 18, 19]

expected_result = [8, 18, 11, 15, 5, 4, 14, 9, 19, 1,
                   7, 17, 6, 16, 10, 13, 3, 12, 2, 0]

print(alphabetic_number_sort(input_list) == expected_result)
Prints True

## D
- Working with lists
- Dict with ints as key and strings (words) as values

## A
High Level:
1. Initialize a dict with integers 0 - 19 as keys and corresponding english word
as value (string)
2. Define a helpeer function that returns the english word of the int that is passed
to it as argument
3. Create a shallow copy of the list, sort it using the helper function as the key function
4. return new list

## C
Code!