P:
Write a function that takes a list of lists that represents a 3x3 matrix and
returns the transpose of the matrix.

i:
- list of lists (matrix)
o:
- list of lists (matrix) transposed
RULES:
ex:
- transpose; columns become rows, rows become columns
- Dont mutate original, return new matrix
- 
im:
- matrix has 3 rows and 3 columns (3 nested lists with 3 elements each)
- First element stays in the same position

qs:
- Is the above the definition of a matrix
E:
1 2 3
4 5 6
7 8 9 --> 

1 4 7
2 5 8
3 6 9

D/S:
list of lists
nested lists

Notes:
- coloumns are all at the same index of each row

A:
1. Initialise a new empty list
2. Put each element from the first column into a list
3. Put this list in the empty list
4. Put each element from the second column into a list
5. Put this list in the empty list
6. Repeat for next column
7. Return new list