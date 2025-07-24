def fibonacci(n):
    if n == 1 or n == 2:
        return 1
    
    a, b = 1, 1

    for _ in range(3, n + 1):
        fib_num = a + b
        # print(fib_num)    
        a = b
        b = fib_num
    
    return fib_num

# LS solution only works because of the simultaneous assignment on line 21:
# def fibonacci(nth):
#     if nth <= 2:
#         return 1

#     previous, current = 1, 1
#     for _ in range(3, nth + 1):
#         previous, current = current, previous + current

#     return current

# Test Cases:
print(fibonacci(1) == 1)                  # True
print(fibonacci(2) == 1)                  # True
print(fibonacci(3) == 2)                  # True
print(fibonacci(4) == 3)                  # True
print(fibonacci(5) == 5)                  # True
print(fibonacci(6) == 8)                  # True
print(fibonacci(12) == 144)               # True
print(fibonacci(20) == 6765)              # True
print(fibonacci(50) == 12586269025)       # True
print(fibonacci(75) == 2111485077978050)  # True