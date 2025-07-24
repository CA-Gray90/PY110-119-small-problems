'''
Problem:
Write a function that calculates and returns the index of the first Fibonacci
number that has the number of digits specified by the argument.

I:
- Integer representing a number of digits, i.e. 2 = '11' or any 2 digit number

O:
- An integer representing the index of the first fib num that has that specified num
of digits.


RULES:
Ex:
- First fib num has index of 1
- arg will always be >= 2

Im:
- 

Qs:

Examples:
index:  1. 2. 3. 4. 5. 6.  7  8.  9.  10. 11. 12
fib n: [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]

First fib number with 2 digits has index of 7
First fib number with 3 digits has index 12


D/S:
Dict for memoization technique for finding fib num


Notes:
- coercion of nums in order to get digit length?
- or if divsion by 10, 100, etc gets a certain result:
    13 // 10 >= 1, then it is 2 digits
    144 // 100 >= 1, then it is 3 digits

- 2 -> // 10
- 3 -> // 100
- 4 -> // 1000 etc

helper func to get fib nums
helper func to get divisor represented by the num of digits?


A:
1. get the appropriate divisor from the arg num:
    - i.e. 2 -> 10
    - 3 -> 100 etc...

2. If the arg is 2, simply return 13
3. Start producing fib numbers from the 12 iteration
4. With each number produced, check its length by dividing it by the necessary divisor
5. If the result is >= 1 and < 10 then we have the correct first fib num of that digit
6. Return the index of that fib num

Step 1:
p: Get divisor from arg num
2 -> 10, etc

1. append num - 1 '0's to a '1'
2. convert the result to an int and return it
'''
def fibonacci(n):
    if n <= 2:
        return 1

    lookup[n] = fibonacci(n - 1) + lookup[n - 2]

    return lookup[n]

def get_tens_denominator(n):
    return int(f'{"1".ljust(n, '0')}')

def find_fibonacci_index_by_length(digits):
    if digits == 2:
        return 7

    denom = get_tens_denominator(digits)
    index = 12

    while True:
        fib_num = fibonacci(index) # 13 -> 233
        if 10 > (fib_num // denom) >= 1: # 233 // 1000 = 0 -> False
            return index
        index += 1 # index = 14

lookup = {
    1 : 1,
    2 : 1
}

# print(get_tens_denominator(3))
# All of these examples should print True
# The first 12 fibonacci numbers are: 1 1 2 3 5 8 13 21 34 55 89 144
print(find_fibonacci_index_by_length(2) == 7)
print(find_fibonacci_index_by_length(3) == 12)
print(find_fibonacci_index_by_length(10) == 45)
print(find_fibonacci_index_by_length(16) == 74)
print(find_fibonacci_index_by_length(100) == 476)
print(find_fibonacci_index_by_length(1000) == 4782)

# Next example might take a little while on older systems
# print(find_fibonacci_index_by_length(10000) == 47847)