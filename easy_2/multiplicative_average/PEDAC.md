#### PEDAC - Multiplicative Average *Easy2*
# P:
Problem Statement:
Write a function that takes a list of positive integers as input, multiplies
all of the integers together, divides the result by the number of entries in
the list, and returns the result as a string with the value rounded to three
decimal places.

Inputs:
- list of positive integers

Output:
- string value to 3 decimal places
- string value is the result of:
    - all integers in list input multiplied together, divided by the number of 
    numbers in the list

RULES:
Explicit:
- result returned must be a string and rounded to 3 decimal places
- result is calculated by:
    1. multiplying all entries in the list argument together
    2. dividing the result by the number of entries
    3. result rounded to 3 decimal places and coerced to a string
Implicit:
- List will always have at least 2 numbers

Questions:

# E
# All of these examples should print True
print(multiplicative_average([3, 5]) == "7.500")
print(multiplicative_average([2, 5, 8]) == "26.667")
print(multiplicative_average([2, 5]) == "5.000")
print(multiplicative_average([1, 1, 1, 1]) == "0.250")
print(multiplicative_average([2, 5, 7, 11, 13, 17]) == "28361.667")

# D

# Algorithm
1. Take each number from the list and multiply them together
2. Take the result of that operation and divide it by the number of entries
in the list argument
3. Round the number to 3 decimal places
4. Coerce the result into a string and then return it

Detailed:
1. SET a result variable to `1`
2. LOOP for each element in the list argument:
    - 1. Multiply that element by the value of result then save that to result
    - 2. Continue till we've iterated through all the list elements
3. Return the result as an f-string using formating to 3 decimal places