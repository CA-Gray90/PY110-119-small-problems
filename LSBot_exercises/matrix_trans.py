'''
Problem:
Given a matrix (list of lists) containing integers, create a new matrix where
each row contains only the even numbers from the original row, and each even number is squared.

I: A matrix - a list of lists containing integers

O: Return a matrix where each 'row' contains only even numbers from original
- even number is sqared

RULES:
Ex:
- Matrix - def list of lists of ints
- only get even numbers
- even nums must be squared num * num or num**2
- return a new matrix
- Final implementation must use a single comprehension with a nested comprehension

Im:
- matrixs can have rows of varying lengths
- return same amount of rows
- Empty list if no even nums

Qs:

Examples:
I: [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]
O: -> 2, 4] [6, 8], [10, 12]
-> [[4, 8], [36, 64], [100, 144]]

D/S:
matrix - list of lists
list

Notes:
- num**2 gives the square
- evens: num % 2 == 0 
- start with for loops, then refactor into comprensions
- inner lists 'rows'

A:
High Level:
- Iterate through the matrix and get the first row
- iterate through the row
- for each number in row check if it is even
- If it is even, square it, then append it to a new list (inner) 'row'
- Once weve gone through each number in the current row, append this new row to another new list matrix
- Then get the next row from the original matrix
- repeat steps 2 - 6
- return new matrix
'''

def transform_matrix(matrix):
    # even_sq_matrix = [] # outer structure

    # for row in matrix:
    #     evens_row = [] # inner row

    #     for num in row:
    #         if num % 2 == 0: # selection
    #             evens_row.append(num**2) # transformation
    #     even_sq_matrix.append(evens_row)
    
    # return even_sq_matrix

    return [[num**2 for num in row if num % 2 == 0] for row in matrix]

# Test cases
matrix1 = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

matrix2 = [
    [1, 3, 5],
    [2, 4, 6, 8],
    [7, 9, 11, 13],
    [10, 12, 14]
]

print(transform_matrix(matrix1) == [[4, 16], [36, 64], [100, 144]])
# Expected: [[4, 16], [36, 64], [100, 144]]

print(transform_matrix(matrix2) == [[], [4, 16, 36, 64], [], [100, 144, 196]])
# Expected: [[], [4, 16, 36, 64], [], [100, 144, 196]]