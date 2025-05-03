# Given two sets of student names, return a dictionary with:
    # - 'common': students in both classrooms
    # - 'only_in_first': students only in classroom1
    # - 'only_in_second': students only in classroom2
    # - 'in_either': all unique students

def analyze_classroom(set_1, set_2):
    return {
        'common' : set_1.intersection(set_2),       # '&'
        'only_in_first' : set_1.difference(set_2),  # '-'
        'only_in_second' : set_2.difference(set_1), # '-'
        'in_either' : set_1.union(set_2)            # '|'
    }

# PCODE:
# Initialize a dictionary = data
# assign key 'common' to return value (set) of intersection of two sets
# assign key 'only_in_first' to return value of difference between set_1 - set_2
# assign key 'only_in_second' to difference between set_2 - set_1
# assign 'in_either' to return value of union between two sets (unique members)
# return this dict

# Example:
classroom1 = {'Alice', 'Bob', 'Charlie', 'David'}
classroom2 = {'Bob', 'Charlie', 'Eve', 'Frank'}

print(analyze_classroom(classroom1, classroom2))
# Expected output: 
# {
#   'common': {'Bob', 'Charlie'},
#   'only_in_first': {'Alice', 'David'},
#   'only_in_second': {'Eve', 'Frank'},
#   'in_either': {'Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank'}
# }