# PEDAC - Sequence Count *Easy3*
## P
Problem Statement:
Create a function that takes two integers as arguments. The first argument is a count,
and the second is the starting number of a sequence that your function will create.
The function should return a list containing the same number of elements as the count argument.
The value of each element should be a multiple of the starting number.

Inputs:
- 2 arguements:
    - First is an integer which is a count
    - Second is the starting integer of the sequence the function will create

Outputs:
- Returns a list
- List contains a sequence of integers with the first element being the 2nd argument

RULES:
Explicit:
- Only takes integers
- Each element of the sequence returned MUST be a multiple of the 2nd argument
- The first element of the sequence is the 2nd argument
- Returns a list
- Sequence contains same elements as the count argumenet
- count argument will always be an integer >= 0
- If count is 0, it should return an empty list
- Starting number can be any integer

Implicit:
- A positive start number results in a ascending sequence
- A negative start number results in a descending sequence
- A start of 0 results in a sequence of 0s

Questions:

## E
These examples should print `True`
print(sequence(5, 1) == [1, 2, 3, 4, 5])          # True
print(sequence(4, -7) == [-7, -14, -21, -28])     # True
print(sequence(3, 0) == [0, 0, 0])                # True
print(sequence(0, 1000000) == [])                 # True

## D
List

## A
High Level
1. For `count` number of times, add multiples of `start num` to a new list
2. return the list

Lower level:
1. Initialize an empty list: `result`
2. WHILE LOOP: While count > 0:
    1. Add `start` num to `result`
    2. Reassign `start` to `start` * 2
    3. Reassign `count` to `count` - 1
    4. Continue Loop
3. Return `result` list