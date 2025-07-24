def append_to_list(value, lst=None):
    if lst is None: # More precise than checking using truthiness; 'if not lst:'
        lst = []
    lst.append(value)
    return lst

print(append_to_list(1) == [1])
print(append_to_list(2) == [2])
print(append_to_list(3, []) == [3])
print(append_to_list(4, [5, 6]) == [5, 6, 4])

'''
Intent:
A function that appends to a given list and returns it. If no list is given, it creates a new list,
appends the given value to that, and then returns it.

Line by line:
Function def - 2 args, param names: value, lst=[] (default arg is an empty list)
appends value to the list
retusn lst

Output as is:
print -> True -> [1]
print -> False -> [1, 2]

Intended output:
-> [1]
-> [2]

Bug:
Using a default argument that is mutable can result in unexpected behaviour. 
The function creates one default argument when initialized which is then referenced every time 
the function is called. The same default argument list is being referenced by the function
each time it is called and we are mutating that list, not creating a new one for each
function call.

Solution Algorithm:
In the function def, change the default arg of `lst` to None
If lst == None then create a new list object
append the value to the lst, either the new one or the one passed as argument
Return the lst

Solution Code:
'''