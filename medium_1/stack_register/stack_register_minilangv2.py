VALID_TOKENS = {'ADD', 'DIV', 'MULT', 'REMAINDER', 'SUB', 'PUSH',
                'POP', 'PRINT'}

def invalid_tokens(token_list):
    invalid_tokens = []

    for token in token_list:
        if token.upper() not in VALID_TOKENS:
            try:
                int(token)
            except ValueError:
                invalid_tokens.append(token)
    return invalid_tokens

def perform_operation(token, stack, register):
    match token.upper():
        case "ADD":
            register += stack.pop()
        case "DIV":
            register //= stack.pop()
        case "MULT":
            register *= stack.pop()
        case "REMAINDER":
            register %= stack.pop()
        case "SUB":
            register -= stack.pop()
        case "PUSH":
            stack.append(register)
        case "POP":
            register = stack.pop()
        case "PRINT":
            print(register)
        case _:
            register = int(token)
    return register

def minilang(program):
    stack = []
    register = 0
    token_list = program.split()

    invalid_token_list = invalid_tokens(token_list)
    
    if not invalid_token_list:
        for token in token_list:
            try:
                register = perform_operation(token, stack, register)
            except IndexError:
                print(f'StackError: Cannot perform operation on an empty stack.')
                return 'StackError'
            except ZeroDivisionError:
                print(f'ZeroDivisionError: Cannot divide / modulo by Zero.')
                return 'ZeroDivisionError'
    else:
        print(f'TokenError: Invalid tokens: {', '.join(invalid_token_list)}.')
        return 'TokenError'

    return register

# Test cases:
minilang('PRINT')
# 0

minilang('5 PUSH 3 MULT PRINT')
# 15

minilang('5 print PusH 3 PRINT add PRINT')
# 5
# 3
# 8

minilang('5 print load PusH 3 PRINT remove add PRINT') # Token error
# # 5
# # 3
# # 8

minilang('PUSH POP POP PRINT') # Empty stack
# # # 5

minilang('3 PUSH 4 PUSH 0 PUSH PRINT DIV') # 0, Divide by 0 error
# # 5
# # 10
# # 4
# # 7

minilang('3 PUSH PUSH 7 DIV MULT PRINT')
# # 6

minilang('4 PUSH PUSH 7 REMAINDER MULT PRINT')
# 12

minilang('-3 PUSH 5 SUB PRINT')
# # 8

minilang('6 PUSH')
# (nothing is printed)