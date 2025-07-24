def sequence(count, start):
    result = []
    new_element = 0

    while count > 0:
        new_element += start
        result.append(new_element)
        count -= 1

    return result

def sequence(count, start):
    result = []
    new_element = 0

    for _ in range(count):
        new_element += start
        result.append(new_element)

    return result

# Refactored into a comprehension
def sequence(count, start):
    return [start * multiplier for multiplier in range(1, count + 1)]

# Test Cases:
print(sequence(5, 1) == [1, 2, 3, 4, 5])          # True
print(sequence(4, -7) == [-7, -14, -21, -28])     # True
print(sequence(3, 0) == [0, 0, 0])                # True
print(sequence(0, 1000000) == [])                 # True