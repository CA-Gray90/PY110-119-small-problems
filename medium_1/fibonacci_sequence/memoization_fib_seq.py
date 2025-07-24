lookup = {
    1 : 1,
    2 : 1
}

def fibonacci(n):
    if n <= 2:
        return 1

    lookup[n] = fibonacci(n - 1) + lookup[n - 2]

    return lookup[n]

print(fibonacci(1) == 1)         # True
print(fibonacci(2) == 1)         # True
print(fibonacci(3) == 2)         # True
print(fibonacci(4) == 3)         # True
print(fibonacci(5) == 5)         # True
print(fibonacci(6) == 8)         # True
print(fibonacci(12) == 144)      # True
print(fibonacci(20) == 6765)                    # True
print(fibonacci(40) == 102_334_155)             # True
print(fibonacci(70) == 1_903_924_907_091_35)    # True

# print(lookup)