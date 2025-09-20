def recursion_countdown(num):
    if num == 0:
        print('Bottom of recursive call!')
        return 'bottom'
    num -= 1
    print(f'num value before recursive call: {num}')

    bottom = recursion_countdown(num)

    print(f'num value after recursive call {num}, {bottom}')

num = 3
recursion_countdown(num)
print(f'recusion finished final return num:{num}')