P:
Write a function that takes an arbitrary MxN matrix, rotates it clockwise by
90-degrees as described above, and returns the result as a new matrix.
The function should not mutate the original matrix.

i:
- matrix of any size m x n
o:
- matrix rotated 90 degrees clockwise

RULES:
ex:
- rotate 90 degrees clockwise
- must rotate any size matrix m x n
- return new matrix

im:
- rows become collumns. Row length becomes collum length

qs:

E:
1 2 3
4 5 6 ->

4 1
2 5
3 6

1 2 3
4 5 6
7 8 9 ->

7 4 1
8 5 2
9 6 3

D/S

Notes:
- column 1 (bottom to top) becomes row one (left to right)
- column 2 (bottom to top) becomes row two (left to right)
- etc
- Think about further rotations?

A:
1. For each column in the original matrix, iterate through the elements bottom to top
2. place each element into a new list
3. place this list in another list (it is now the first row of the 90 degree rotated list)
4. continue with each column in the original matrix
5. return the rotated matrix

1. Iterate through column elements bottom to top
    - get the length of the column
    - for each row index, get the bottom column element
