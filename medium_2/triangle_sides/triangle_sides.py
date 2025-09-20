def invalid_triangle(num1, num2, num3):
    num_list = [num1, num2, num3]
    
    if 0 in num_list:
        return True
    
    # largest_side = max(num_list)
    # num_list.remove(largest_side)

    # if sum(num_list) <= largest_side:
    #     return True

    num_list.sort()
    if num_list[0] + num_list[1] <= num_list[2]:
        return True
    return False

def triangle(num1, num2, num3):
    if invalid_triangle(num1, num2, num3):
        return 'invalid'

    # if num1 == num2 == num3:
    #     return 'equilateral'
    
    # if num1 == num2 or num2 == num3 or num1 == num3:
    #     return 'isosceles'

    # return 'scalene'
    match len(set([num1, num2, num3])):
        case 1:
            return 'equilateral'
        case 2:
            return 'isosceles'
        case 3:
            return 'scalene'

# Test cases:
print(triangle(3, 3, 3) == "equilateral")  # True
print(triangle(3, 3, 1.5) == "isosceles")  # True
print(triangle(3, 4, 5) == "scalene")      # True
print(triangle(0, 3, 3) == "invalid")      # True
print(triangle(3, 1, 1) == "invalid")      # True
print(triangle(3, 2, 5) == "invalid")      # True