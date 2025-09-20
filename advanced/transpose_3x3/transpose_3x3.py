def transpose(matrix):
    # transposed = []
    # for idx in range(len(matrix[0])):
    #     column = []
    #     for row in matrix:
    #         column.append(row[idx])
    #     transposed.append(column)
    
    # return transposed

    return [[row[idx] for row in matrix] for idx in range(len(matrix))]

def transpose(matrix):
    # zip makes a new list with tuples ctonaing an element from each iterable passed to it
    # unpacks the list passing in the nested lists essentially -> zip(matrix[0], matrix[1], matrix[2])
    
    return [list(column) for column in zip(*matrix)]

matrix = [
    [1, 5, 8],
    [4, 7, 2],
    [3, 9, 6],
]

new_matrix = transpose(matrix)

print(new_matrix == [[1, 4, 3], [5, 7, 9], [8, 2, 6]]) # True
print(matrix == [[1, 5, 8], [4, 7, 2], [3, 9, 6]])     # True