def is_whole_num(num):
    return num % int(num) == 0

def is_prime(num):
    if num == 1:
        return False
    
    for divisor in range(2, num):
        result = num / divisor
        if is_whole_num(result):
            return False
        
    return True

# LS simple solution:
# def is_prime(num):
#     if num == 1:
#         return False
    
#     for divisor in range(2, num):
#         if num % divisor == 0: # if num is divisible cleannly by divisor modulo will return 0. e.g 4 / 2 == 2, 4 % 2 == 0, ie no remainder.
#             return False
#     return True

# Test Cases:
print(is_prime(1) == False)              # True
print(is_prime(2) == True)               # True
print(is_prime(3) == True)               # True
print(is_prime(4) == False)              # True
print(is_prime(5) == True)               # True
print(is_prime(6) == False)              # True
print(is_prime(7) == True)               # True
print(is_prime(8) == False)              # True
print(is_prime(9) == False)              # True
print(is_prime(10) == False)             # True
print(is_prime(23) == True)              # True
print(is_prime(24) == False)             # True
print(is_prime(997) == True)             # True
print(is_prime(998) == False)            # True
print(is_prime(3_297_061) == True)       # True
print(is_prime(23_297_061) == False)     # True