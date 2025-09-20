'''
P:
Write two functions: one that takes a Rational number as an argument, and
returns a list of the denominators that are part of an Egyptian Fraction
representation of the number, and another that takes a list of numbers in the
same format, and calculates the resulting Rational number.

You will need to use the Fraction class provided by the fractions module.

rules/definitions:
- rational number:
    - Any number that can be represented as a result of division between two integers
    - e.g 1/2, 1/5, 4/2, 21/7, 23/7, etc

- numerator = top number in a fraction ------> 1     1
                                              ---   ---
- denominator = bottom number in a fraction -> 2  ,  3,    etc

- unit fraction
    - a fraction with numerator being 1
    - e.g 1/2, 1/3 etc

- egyptian fraction:
    - The distinct (unique) unit fractions that make up any rational number
    - e.g. 2 as an egyptian fraction:
        2 = 1/1 + 1/3 + 1/6

Function 1 (def egyptian):
i: 
- rational number (integer)

o:
- list of integers (as per rules)

rules:
- list must contain integers that are the denominators of the unit fractions
that make up the rational number given.

E:

Fraction(2/1)

print(egyptian(Fraction(2, 1)))      # [1, 2, 3, 6]
print(egyptian(Fraction(137, 60)))   # [1, 2, 3, 4, 5]
print(egyptian(Fraction(3, 1))) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 230, 57960]

D:

A:
Greedy Algorithm:
- With rational number a/b:
    - Find the greatest unit fraction that can go into a/b
    - check 1 / n where n starts at 1 and increments by 1 till we find the largest
    unit fraction that is <= a/b
    - subtract the unit fraction from a/b to get a new result a/b
    - repeat process until the remainder is 0 or a unit fraction

-main-
- import Fraction from fractions
- import isclose from math

- SET the given fraction to a var `fraction`
- SET a var `denominator` to 1
- SET a results list to empty list

> loop while True:

    > Nest another while True loop:
        - Check if the fraction: 1 / `denominator` <= `fraction` or if it is close (using isclose())
            - IF True:
                - Add denominator to results list
                - break out of inner loop
            - Otherwise increment denominator by 1

    - Check whether the sum of the denominators add up to the `original` given fraction (helper):
        - IF True:
            - break out of outer loop

    - SET the result of subtracting the fraction(1 / denom) from `fraction` to `fraction` (reassignment)
    - Increment denominator by 1

- Return the result list

CC?
