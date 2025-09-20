P:
Write a function that takes an integer as an argument and returns the next
featured number greater than the integer. Issue an error message if there is
no next featured number.

i:
- Takes an integer

o:
- returns an integer (next featured number)

RULES:
ex:
- Featured number is:
    - odd number
    - multiple of 7
    - all digits in num occuring exacltly once
- largest possible featured number is 9876543201
- Must return an error message if no featured number:
    - 'There is no next possible number that fufills this requirements'
im:
- 0 obviously returns 7

qs:

D/S:
- Similar to creating a list of fibonacci numbers we must create a list of 
featured numbers?

- helper function to check if a number is a featured number

Notes:

A:
1. Take the number given, and get the closest multiple of 7 that is greater than
the given number
2. Check if this number is a 'featured number'
3. If it is, return it, else add seven and check again.
4. Continue to add 7 and check again until we get a featured number
5. Return this featured number