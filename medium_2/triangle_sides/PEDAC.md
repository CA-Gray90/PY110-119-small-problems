'''
Problem:
Write a function that takes the lengths of the three sides of a triangle as
arguments and returns one of the following four strings representing the
triangle's classification: 'equilateral', 'isosceles', 'scalene', or 'invalid'

I:
- 3 numbers/integers or float (triangle sides)
O:
- string (state of triangle)

RULES:
Ex:
- equilateral: All sides are equal
- isoceles: 2 sides are equal
- scalene: all sides are different

- sides must have length greater than 0, else invalid
- two shortest sides must have a total greater than length of longest side 
or longest side is less than total of other 2 sides

Im:
Qs:

Examples:
print(triangle(3, 3, 3) == "equilateral")  # True
print(triangle(3, 3, 1.5) == "isosceles")  # True
print(triangle(3, 4, 5) == "scalene")      # True
print(triangle(0, 3, 3) == "invalid")      # True
print(triangle(3, 1, 1) == "invalid")      # True

D/S:
Maybe a list to manipulate and check and store the numbers

Notes:
- Check for 0 first
- must determine which number is largest out of 3 to use for 2nd rule
    - max?
- helper functions for each triangle type if not invalid

A:
1. If any number passed to triangle is 0, return 'invalid'
2. Get the largest number out of the 3, or one of the largest
3. If the total of the other two numbers is less than the largest, then return
'invalid'
4. Check if all 3 nums are equal, return 'equilateral'
5. check if 2 of the sides are equal then return 'isoceles'
6. Otherwise the triangle is valid and is a scalene (return 'scalene')

Step 5 - cehck if two sides are equal
3, 7, 3
if side 1 == side 2 or side 2 == side 3 or side 1 == side 3:
    isoceles
'''
