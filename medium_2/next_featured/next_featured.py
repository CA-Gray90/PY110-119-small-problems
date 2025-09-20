LARGEST_FEATURED_NUM = 9876543201

def no_repeating_digits(num):
    # str_num = str(num)

    # for d in str_num:
    #     if str_num.count(d) > 1:
    #         return False
    # return True

    return len(set(str(num))) == len(str(num))

def is_featured_num(num):
    # if num % 7 == 0\
    # and num % 2 != 0\
    # and no_repeating_digits(num):
    #     return True
    # return False

    return num % 7 == 0\
            and num % 2 != 0\
            and no_repeating_digits(num)

def next_featured(num):
    if num >= LARGEST_FEATURED_NUM:
        return 'There is no possible number that fulfills those requirements.'
    
    next_multiple_of_7 = num + (7 - (num % 7))

    if next_multiple_of_7 % 2 == 0:
        next_multiple_of_7 += 7
    
    while next_multiple_of_7 <= LARGEST_FEATURED_NUM:
        if is_featured_num(next_multiple_of_7):
            return next_multiple_of_7
        else:
            next_multiple_of_7 += 14

# LS solution
# def to_odd_multiple_of_7(number):
#     number += 1
#     while number % 2 == 0 or number % 7 != 0:
#         number += 1

#     return number

# def all_unique(number):
#     digits = list(str(number))
#     return len(digits) == len(set(digits))

# def next_featured(number):
#     MAX_FEATURED = 9876543201
#     featured_num = to_odd_multiple_of_7(number)

#     while featured_num <= MAX_FEATURED:
#         if all_unique(featured_num):
#             return featured_num

#         featured_num += 14

#     return "There is no possible number that fulfills those requirements."

print(next_featured(12) == 21)                  # True
print(next_featured(20) == 21)                  # True
print(next_featured(21) == 35)                  # True
print(next_featured(997) == 1029)               # True
print(next_featured(1029) == 1043)              # True
print(next_featured(999999) == 1023547)         # True
print(next_featured(999999987) == 1023456987)   # True
print(next_featured(9876543186) == 9876543201)  # True
print(next_featured(9876543200) == 9876543201)  # True

error = ("There is no possible number that "
         "fulfills those requirements.")
print(next_featured(9876543201) == error)       # True