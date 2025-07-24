# Recursion example:
# def sum_recursive(n): # -> 1
#     if n == 1:
#         return 1

#     return n + sum_recursive(n - 1) # -> 12 + sum_recursive(11)
#                                         # -> 11 + sum_recursive(10)
#                                             # -> 10 + sum_recursive(9)
#                                                 # -> 9 + sum_recusive(8)
#                                                     # ... etc till n == 1

# print(sum_recursive(12))

def fibonacci(n): # -> 6
    if n == 1:
        return 1
    if n == 2:
        return 1
    # print(n)
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(1) == 1)         # True
print(fibonacci(2) == 1)         # True
print(fibonacci(3) == 2)         # True
print(fibonacci(4) == 3)         # True
print(fibonacci(5) == 5)         # True
print(fibonacci(6) == 8)         # True
print(fibonacci(12) == 144)      # True
print(fibonacci(20) == 6765)     # True
# print(fibonacci(40) )#== 6765)     # True