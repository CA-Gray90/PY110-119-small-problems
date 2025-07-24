# def sum(numbers, factor):
#     return factor * sum(numbers)

# numbers = [1, 2, 3, 4]
# print(sum(numbers, 2) == 20)

'''
Intent:
A function that returns the sum of a list of numbers mutliplied by a factor
passed to it

Line by line:
1. def a function `sum` that takes 2 args, param names: numbers (list), factors (int)
2. return factor (int) * sum(numbers) -> Error here

Output as is:
-> Will output an Error: Second arg expected by sum() ?

Intended output:
-> if numbers = [1, 2, 3, 4] and factor == 2
output should b ->> 20

Bug:
We've defined a function called `sum()` but python has its own built in function called `sum()`.
We are effectively shadowing the built function of the same name. When we attempt to use the built in sum
to calculate the total of numbers inside the function, it instead calls the function we have defined which is expecting a second argument. 
We've unintentially created a recursive function (a function that calls itself).

Solution Algorithm:
Change the name of sum() to `factor_sum` or similar to avoid the shadowing.

Solution Code:
'''

def factor_sum(numbers, factor):
    return factor * sum(numbers)

numbers = [1, 2, 3, 4]
print(factor_sum(numbers, 2) == 20)