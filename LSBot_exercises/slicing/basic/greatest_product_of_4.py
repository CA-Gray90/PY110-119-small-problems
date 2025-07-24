# # Create a function that takes a string argument of digits and returns the greatest product of 
# # 4 consecutive digits out of the string of digits. The string will always have more than
# # 4 digits
# def greatest_product(digit_string):
#     results = []
#     idx = 0
#     while idx <= (len(digit_string) - 4):
#         product = 1
#         for digit in digit_string[idx:idx + 4]:
#             product *= int(digit)
#         results.append(product)
#         idx += 1
    
#     return max(results)

# def greatest_product(digit_string):
#     results = []
#     for idx in range(len(digit_string[:-3])):
#         product = 1
#         for digit in digit_string[idx:idx + 4]:
#             product *= int(digit)
#         results.append(product)
    
#     return max(results)

# def greatest_product(digit_string):
#     largest = 0
#     for idx in range(len(digit_string) - 3):
#         product = 1
#         for digit in digit_string[idx:idx + 4]:
#             product *= int(digit)
#         if product > largest:
#             largest = product
    
#     return largest

def calculate_product(digits):
    product = 1
    for digit in digits:
        product *= int(digit)
    return product

def greatest_product(digit_string):
    return max(calculate_product(digit_string[idx:idx + 4])
               for idx in range(len(digit_string) - 3))


# PCODE:
# need a list to keep track of products, then use the list to return the greatest product (max()?)
# 1. Take the first 4 digits of the string
# 2. Get the product and add it to a list
# 3. Take the next 4 digits of the string
# 4. Get the product and add it to the list
# 5. Repeat till string is exhausted (We no longer can get 4 digits)
# 6. Return the largest product from the list


# Test cases
print(greatest_product('23456') == 360)      # 3 * 4 * 5 * 6
print(greatest_product('3145926') == 540)    # 5 * 9 * 2 * 6
print(greatest_product('1828172') == 128)    # 1 * 8 * 2 * 8
print(greatest_product('123987654') == 3024) # 9 * 8 * 7 * 6