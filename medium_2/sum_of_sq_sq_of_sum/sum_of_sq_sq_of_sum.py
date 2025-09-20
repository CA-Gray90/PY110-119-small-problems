def get_first_count_nums(num):
    return list(range(1, num + 1))

def get_square_of_sums(num_list):
    return sum(num_list)**2

def get_sum_of_squares(num_list):
    return sum([num**2 for num in num_list])

def sum_square_difference(num):
    numbers_list = get_first_count_nums(num)

    sq_of_sums = get_square_of_sums(numbers_list)
    sum_of_sqs = get_sum_of_squares(numbers_list)

    return sq_of_sums - sum_of_sqs

print(sum_square_difference(3) == 22)          # True
# 22 --> (1 + 2 + 3)**2 - (1**2 + 2**2 + 3**2)

print(sum_square_difference(10) == 2640)       # True
print(sum_square_difference(1) == 0)           # True
print(sum_square_difference(100) == 25164150)  # True