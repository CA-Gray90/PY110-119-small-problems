# PEDAC - Fibonacci Sequence procedural
## P
Write a function called fibonacci that computes the nth Fibonacci number,
where nth is an argument passed to the function

I:
- Takes an integer, `n`

O:
- Returns the `n`th fibonacci number as an integer

RULES:
ex:
- Fibonacci number is a number that is the sum of the previous two numbers:
    - i.e: Start is n = 1 -> 1
    n = 2 -> 1
    n = 3 -> 1 + 1 = 2
    n = 4 -> 1 + 2 = 3
    n = 5 -> 2 + 3 = 5
    n = 6 -> 3 + 5 = 8
    n = 7 -> 13
    n = 8 -> 21
    ...
- mathematically represented as F(n) = F(n - 1) + F(n - 2)
- Should not use recursion in this solution
- 

im:
- Given a positive int greater than 0

Q's:
- 

## E

F(6) = 8
-> F(6 - 1) + F(6 - 2) = f(5) + f(4) this is probably leading to a recursive approach

print(fibonacci(1) == 1)                  # True
print(fibonacci(2) == 1)                  # True
print(fibonacci(3) == 2)                  # True
print(fibonacci(4) == 3)                  # True
print(fibonacci(5) == 5)                  # True
print(fibonacci(6) == 8)                  # True
print(fibonacci(12) == 144)               # True
print(fibonacci(20) == 6765)              # True
print(fibonacci(50) == 12586269025)       # True
print(fibonacci(75) == 2111485077978050)  # True

## D

NOTES:
- Need to build up the sequence from start till `n`
- start is always 1, 1
- f(1) always 1
- f(2) always 1
- f(3) == 1 + 1

## A
High Level
1. Create a range of numbers from 2 till `n`
2. For each of number in this range, calculate the current fibonacci number by adding together the two previous numbers
3. Continue to produce fibonacci numbers till we get to `n` in the range
4. Return the final number

Step 2:
starting position of n is 2:
    initialize 2 variables:
        - a = 1, 
        - b = 1
        These will be the previous two numbers and will change as we iterate
        - c = a + b
        - a = b
        - b = c
        continue to next iteration

## C

# Fibonacci Memoization
## P
Use memoization to calculate the fibonacci number at `n`

## E
f(6) -> f(5) + f(4)
-> f(4) is already calculated in f(5)
## D

## A

