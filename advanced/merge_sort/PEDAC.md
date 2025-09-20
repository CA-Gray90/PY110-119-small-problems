# P
Problem:
Write a function that takes a list argument and returns a new list that
contains the values from the input list in sorted order. The function should
sort the list using the merge sort algorithm as described.

I:
- A list of all the same elements, either ints or strings
O:
- A new list with all elements sorted, as per merge sort algorithm

RULES:
Ex:
- Merge sort Algorithm: 
    - 1. Divide list of elements into 2 sublists. 
    - 2. Continually divide sublists into two more sublists until we get nested lists containing single elements
    - 3. Once we have nested lists of single elements:
        - Sort pair of nested sublists into a sorted list
        - continually work our way back up sorting two concurrent lists and returning a sorted list
    4. Finally return the sorted list.

- Must be using a recursive function

IM:
- input list may have uneven amount of elements
qs:

E:

D/S:

Notes:
- a list of a single element is considered sorted
- a list with single element is our base case

- Recursive function must first divide into sublists on the way down
- On the way up it must merge two sublists together and return it
- base case is a list with one element (this is considered sorted)

- Check one level before base case as a way to easily understand the recusive action?
    - what is being returned, what is happening with the recursive function call

A:
1. If the list has one element, return it
2. Divide the list into two sublists:
    For BOTH sublists:

    - If the sublist has a single element, return it
    - Else divide the sublist into two more sublists
        - If the 2nd level sublist has a single element, return it
        - Else divide this sublist into 2 further sublists.
            - Keep repeating till we hit a list with one element
                (This is our recursion)

3. sort the two sublists (Will be starting with 2 lists of single elements)
4. Return the new merged list
    - Next level up: sort the two sorted sublists and return new sorted list
        - next level up: sort the two sorted sublists and return new list
            - continue (This is the return of the recursive function)

5. Once recursive functions have fully returned we sort the two sublists and return a new sorted list


