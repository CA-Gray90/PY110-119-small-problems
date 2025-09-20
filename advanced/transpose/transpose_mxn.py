# Change the function so it transpose a matrix of any size, not necessarily square

def transpose(matrix):
    # transposed = []
    # row_length = len(matrix[0])

    # for idx in range(row_length):
    #     column = []
    #     for row in matrix:
    #         column.append(row[idx])
    #     transposed.append(column)

    # return transposed

    return [[row[idx] for row in matrix] for idx in range(len(matrix[0]))]

# All of these examples should print True
print(transpose([[1, 2, 3, 4]]) == [[1], [2], [3], [4]])
print(transpose([[1], [2], [3], [4]]) == [[1, 2, 3, 4]])
print(transpose([[1]]) == [[1]])

matrix_3_by_5 = [
    [1, 2, 3, 4, 5],
    [4, 3, 2, 1, 0],
    [3, 7, 8, 6, 2],
]
expected_result = [
    [1, 4, 3],
    [2, 3, 7],
    [3, 2, 8],
    [4, 1, 6],
    [5, 0, 2],
]

print(transpose(matrix_3_by_5) == expected_result)