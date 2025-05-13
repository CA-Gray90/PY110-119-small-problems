# Write a program that solicits six (6) numbers from the user and prints a
# message that describes whether the sixth number appears among the first five.

# nums = []

# nums.append(input('Enter the 1st number: '))
# nums.append(input('Enter the 2nd number: '))
# nums.append(input('Enter the 3rd number: '))
# nums.append(input('Enter the 4th number: '))
# nums.append(input('Enter the 5th number: '))
# num_to_check = input('Enter the last number: ')

# if num_to_check in nums:
#     print(f'{num_to_check} is in {nums[0]},{nums[1]},{nums[2]},{nums[3]},'
#           f'{nums[4]}')
# else:
#     print(f'{num_to_check} is not in {nums[0]},{nums[1]},{nums[2]},'
#           f'{nums[3]},{nums[4]}')

# # LS Solution:

# nums_string = ','.join(nums) # Initializing a string to use later

# if num_to_check in nums:
#     print(f'{num_to_check} is in {nums_string}')
# else:
#     print(f'{num_to_check} is not in {nums_string}')

# V2:
def get_numbers():
    abrevs = ['1st', '2nd', '3rd', '4th', '5th']
    return [input(f'Enter the {abrev} number: ') for abrev in abrevs]

def display_confirmation(lst, check_num):
    string_lst = ','.join(lst)
    confirmation = 'is in' if check_num in lst else "isn't in"
    print(f'{check_num} {confirmation} {string_lst}')
    
def main():
    nums_list = get_numbers()
    check_num = input('Enter the last number: ')
    display_confirmation(nums_list, check_num)

main()

# Example:
# Enter the 1st number: 25
# Enter the 2nd number: 15
# Enter the 3rd number: 20
# Enter the 4th number: 17
# Enter the 5th number: 23
# Enter the last number: 17

# 17 is in 25,15,20,17,23.