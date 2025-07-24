def decrease(counter):
    return counter - 1

counter = 10

for _ in range(10):
    print(counter)
    counter = decrease(counter)

print('LAUNCH!')

# Line by line:
# 1. function definition 'decrease', that takes one argument with param 'counter'
# 2. function returns value of 'counter' - 1
# 4. global var 'counter' assigned to integer 10
# 6. for loop; iterates through range 0 - 9
# 7. print value of counter
# 8. call to decrease passing in counter as argument, but the return value is not captured in any meaningful way
# 10. print('LAUNCH!')

# Outputs:
# As is, output: 10, 10, 10... ten times, then 'Launch!'
# Now: 10, 9, 8 ... 1, 'LAUNCH!'

# Main problem:
# return value of decrease() is not captured in any meaningful way. var 'counter' is not reassigned to return value of decrease()

# Concepts:
# mutability - integers are immutable, the function decrease() creates a new integer and returns that
# variable scope - global variable 'counter' is unaffected by calling decrease()5 