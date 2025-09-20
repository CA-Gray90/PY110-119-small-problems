def rotate90(matrix):
    row_length = len(matrix[0])

    rotated = []
    for row_idx in range(row_length):
        new_row = []
        for row in matrix:
            new_row.insert(0, row[row_idx])
        rotated.append(new_row)
    
    return rotated

    # row_length = len(matrix[0])

    # rotated = []
    # for row_idx in range(row_length):
    #     new_row = []
    #     for row in matrix[::-1]:
    #         new_row.append(row[row_idx])
    #     rotated.append(new_row)
    
    # return rotated

    # return [[row[idx] for row in matrix[::-1]] \
    #         for idx in range(len(matrix[0]))]

    pass

def rotate90(matrix):
    # transposed = []

    # for idx in range(len(matrix[0])):
    #     new_row = []
    #     for row in matrix:
    #         new_row.append(row[idx])
    #     transposed.append(list(reversed(new_row)))

    # return transposed
    
    return [list(reversed([row[idx] for row in matrix]))
                 for idx in range(len(matrix[0]))]

def rotate90(matrix):
    return [list(reversed(col)) for col in zip(*matrix)]

# Test cases:
matrix1 = [
    [1, 5, 8],
    [4, 7, 2],
    [3, 9, 6],
]

matrix2 = [
    [3, 7, 4, 2],
    [5, 1, 0, 8],
]

new_matrix1 = rotate90(matrix1)
new_matrix2 = rotate90(matrix2)
new_matrix3 = rotate90(rotate90(rotate90(rotate90(matrix2))))

# These examples should all print True
print(new_matrix1 == [[3, 4, 1], [9, 7, 5], [6, 2, 8]])
print(new_matrix2 == [[5, 3], [1, 7], [0, 4], [8, 2]])
print(new_matrix3 == matrix2)