# P
Write a function that takes a positive integer as an argument and returns True
if the number is prime, False if it is not prime.

I:
- Positive int

O:
- Boolean reflecting whether the int is a prime number

RULES:
ex:
- a prime number is evenly divisible by itself and 1 only.
- 1 is not a prime number
- may not use any Python math modules, etc
- will always recieve a positive in

Im:
- 

Q's:

# E
print(is_prime(3) == True)               # True
- 3 / 1 = 3, 3 / 2 = 0.666, 3 / 3 = 1 
print(is_prime(4) == False)
- 4 / 2 = 2, 4 / 3 = 0.75, 4 / 4 = 1              # True
print(is_prime(5) == True)               # True

- A prime number doesnt get a clean result (int) unless dividing by itself and 1

# D
- 

# Notes:
- All numbers are divisible by 1 and itself
- Checking whether any number between 1 and itself produces an int result when dividing
- Could use int() to check for integer? '3.4' causes error when passed to int()
- divide by 1. 3.4 % 3 == 0 -> False, not a whole number

# A
- Get a range of numbers between 1 and the arg num, exclusive
- Check whether dividing the arg num by any in that range produces an int
- If none produces an int result, the number is prime -> return True
- Otherwise stop checking and return False
