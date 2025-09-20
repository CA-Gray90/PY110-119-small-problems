'''
Problem:
Write a function that takes a list as an argument and sorts that list using the
bubble sort algorithm described above. The sorting should be done "in-place" --
that is, the function should mutate the list. You may assume that the list
contains at least two elements.

I:
- a list of at least 2 elements
O:
- sorted list (mutated)

RULES:
Ex:
- Must use the bubble sort algorithm

Im:
Qs:

Examples:

D/S:
- Working with a list, must mutate list

Notes:
- Use a helper function that compares and swaps two values
- Use indexes to iterate through the list
- loop within a loop:
    - outside loop loops over the inner loop
    - inner loop loops through the list

- Outer loop terminates when no swaps are made
- counter to keep track of swaps made?

A:
1. Take the first two values of a list. 
2. Compare them, and swap if necessary.
3. Increment a swap counter
4. Take the next two values of the list.
5. Compare them and swap if necessary.
6. Increment a counter.
7. repeat until iterated through entire list
8. if the swap counter is more than 0, iterate and swap values again
9. Repeat until counter == 0

'''