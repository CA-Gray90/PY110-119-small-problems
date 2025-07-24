'''
Problem:
Write a function that takes one argument, a positive integer, and returns the
sum of its digits.

I:
- an integer

O:
- intger (sum of the digits of the arg int)

RULES:
Ex:
- Takes an int, returns an int

Im:
- return an int
Qs:

Examples:
- sum of digits -> arg == 134, sum of digits == 1 + 3 + 4 = 8

D/S:
- list of ints to sum

Notes:
- sum()
- comprehension to transform int into list of digits (as ints)

A:
1. Get a list of all the digits in the arg int
2. return the sum of all these digits
'''

def sum_digits(num):
    return sum(int(str_num) for str_num in str(num))

# Test cases:
print(sum_digits(23) == 5)              # True
print(sum_digits(496) == 19)            # True
print(sum_digits(123456789) == 45)      # True