P:
Implement a binary_search function that takes a list and a search item as
arguments, and returns the index of the search item if found, or -1 otherwise.
You may assume that the list argument will always be sorted.

i:
- A list and a search item
o:
- Returns the index of the search item, else -1 (as int)

RULES:
ex:
- Must search using the binary algorithm as described
- Must return index or -1 if not found
- Assumes a sorted input list

im:
- input list must be sorted
- assume middle value truncated to nearest int, or floor int
- assume all values in list will be either int or str
- assume to match case for string values
E:
sorted_list = ['a', 'b', 'c', 'd', 'e', 'f']
search_item = 'e'

step 1: middle value: 'c'
'e' comes after 'c'

new area to search = ['d', 'e', 'f']
middle value is 'e'
matches the search value, return the index

2nd Ex:
l = ['a', 'b']
searcj = 'c'

mid_value = 'a'
'a' < 'c'
l = ['b']

D/S:

Notes:
Binary search algorithm:
- Get the middle value of the list
- if it matches the search value, return the index
- if the search item comes before or after the middle value,
seach again but in the half in which the value should be (excluding the middle
value)
- keep repeating till the middle value returned matches the search value

- len(list) // 2 to give us middle value/ index
- list slicing to refine search
- recusive algorithm?
    - base case: list length of 1 which doesn't match the item (return -1)
        or matches the item, return index

- or while loop?
- ticky part is keeping track of the index

A:
1. Get the middle value of the list
2. If it matches the search value, return the index (Base Case)
3. If it comes after the search value, refine the search to the first half of the 
list, excluding the middle value
4. Repeat steps 1 - 3 till the middle value matches the search value 
5. If after the fist iteration, the search value comes after the middle value, refine
the search to search the second half of the list, excluding the middle value
6. repeat steps 1 - 3 till the middle value matches the search value
7. If we get to the final search (list length of 1) and still don't find item ,return -1