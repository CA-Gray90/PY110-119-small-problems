# PEDAC - Rotation
## Ex rotation 1:
### P:
Problem Statement:
Write a function that rotates a list by moving the first element to the end of the list.
Do not mutate the original list but return a new list

RULES:
Explicit: 
-   Do not mutate original list, return new list
-   If the input is an empty list, return an empty list
-   If the input is not a list, return None
-   rotate by one element only

Implicit:
-   May not always receive a list as argument
-   List may contain various data types
-   An empty list must return a new empty list?

Qs:
- Shallow copy suffice?

### E:
Test Cases:
#### All of these examples should print True

print(rotate_list([7, 3, 5, 2, 9, 1]) == [3, 5, 2, 9, 1, 7])
print(rotate_list(['a', 'b', 'c']) == ['b', 'c', 'a'])
print(rotate_list(['a']) == ['a'])
print(rotate_list([1, 'a', 3, 'c']) == ['a', 3, 'c', 1])
print(rotate_list([{'a': 2}, [1, 2], 3]) == [[1, 2], 3, {'a': 2}])
print(rotate_list([]) == [])

#### return `None` if the argument is not a list
print(rotate_list(None) == None)
print(rotate_list(1) == None)

#### the input list is not mutated
lst = [1, 2, 3, 4]
print(rotate_list(lst) == [2, 3, 4, 1])
print(lst == [1, 2, 3, 4])

# D
-   Return a new list, so will probably be initializing a new list object and populating it with elements
from the original list, or modifying a copy

# A
1. Check whether the argument recieved is a list, if not, return `None` 
2. Create a copy of the list (shallow copy)
3. Rotate the list by putting the first element at the end of the list.
4. Return the new list

# C - Code!

# Rotate 2
## P
Problem Statement:
Write a function that rotates the last count digits of a number. To perform the
rotation, move the first of the digits that you want to rotate to the end and
shift the remaining digits to the left.

Input:
- Integer to rotate, `count`

Output:
- Integer with digits rotated

RULES:
Explicit:
- Inputs are both integers
- Must return an integer

Implicit
- 

Qs
- 

## E:
Test Cases:
print(rotate_rightmost_digits(735291, 2) == 735219)  # True
print(rotate_rightmost_digits(735291, 3) == 735912)  # True
print(rotate_rightmost_digits(735291, 1) == 735291)  # True
print(rotate_rightmost_digits(735291, 4) == 732915)  # True
print(rotate_rightmost_digits(735291, 5) == 752913)  # True
print(rotate_rightmost_digits(735291, 6) == 352917)  # True
print(rotate_rightmost_digits(1200, 3) == 1002)      # True

## D:
list to rotate one element of a list
string

## A
1. Convert integer to a string
2. Get a list with the `count` number of digits as elements from the end of the string. (Remove them from the string number.)
3. Rotate the lst by one.
4. Convert the list back into a string and concatenate it back to the original string
5. Coerce this result string back to an int and return it

## C - Code!

# Rotate 3
## PEDAC
### P:
Problem Statement:
Write a function that takes an integer as an argument and returns the maximum
rotation of that integer. You can (and probably should) use the rotate_rightmost_digits
function from the previous exercise.

Maximum Rotation defined:
283947
1st rotation    - `283947` rotated = 839472
2nd             - `8` + `39472` rotated = 894723
3rd             - `89` + `4723` rotated = 897234
4th             - `897` + `234` rotated = 897342
5th             - `8973` + `42` rotated = 897324

897324 is the maximum rotation of 283947

Inputs - An integer

Outputs - Maximum rotation of that integer (an int)

RULES:
Explicit:
- Must be maximally rotated as per above rules
- Must return an int
- leading `0`s are ok to be stripped away since we are return an int
- a single number returns the same number


### E

Test Cases:
print(max_rotation(735291) == 321579)          # True
print(max_rotation(3) == 3)                    # True
print(max_rotation(35) == 53)                  # True
print(max_rotation(8703529146) == 7321609845)  # True

Note that the final sequence here is `015`. The leading
zero gets dropped, though, since we're working with
an integer.

print(max_rotation(105) == 15)                 # True

### D
Converting int to a list of numbers, then mutating this list to complete the task

### A
1. Convert the numbers to a list of numbers
2. Get the length of the list
3. Perform a rotation on the entire list (using the length we got earlier)
4. Reduce the length by one
5. Perform a rotation on the list as determined by `length`.
6. Repeat steps 4 - 5 till length reaches 1
7. Convert the list back to an int list > str > int
8. Return new int

### Code!