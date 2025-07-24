def repeater(s):
    return ''.join([char + char for char in s])

# Test Cases:
print(repeater('Hello') == "HHeelllloo")              # True
print(repeater('Good job!') == "GGoooodd  jjoobb!!")  # True
print(repeater('') == "")                             # True