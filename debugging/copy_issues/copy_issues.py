import copy

original = [[1], [2], [3]]
copied = copy.copy(original)

original[0][0] = 99

print(copied[0] == [1])

'''
Intent:
 - We want to make a copy of a list of lists, then mutate the values in the original

Line by line:
- import copy module
- intialize var `original`
- initialize var `copied` to return val of copy(original)
- mutate the value at original[0][0] to 99 -> [[99], [2], [3]] expected
- print(copied[0]) we expect [1]

Output as is:
- [99] -> False

Intended output:
- [1]

Bug:
- The bug lies in using .copy() which creates a shallow copy of an object. A shallow copy is 
a copy of an object that only duplicates the outermost object. Any nested objects (such as nested lists) 
within are not duplicated, i.e. both the original and the copy will reference the same nested list objects
in memory. 

Solution Algorithm:
use the deepcopy() function from the copy module instead of the copy() function.

Solution Code:
'''

original = [[1], [2], [3]]
copied = copy.deepcopy(original)

original[0][0] = 99

print(copied[0] == [1])