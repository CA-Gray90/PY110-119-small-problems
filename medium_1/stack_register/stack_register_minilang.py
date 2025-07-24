VALID_TOKENS = {
    'stack_dependant': ['ADD', 'DIV', 'MULT', 'REMAINDER', 'SUB', 'POP'],
    'other' : ['PUSH', 'PRINT']
}

ERROR_MSGS = {
    'token' : 'Token Error: Invalid token/s detected: ',
    'stack' : 'Stack Error: Cannot perform operation on an empty stack.',
    'zero_div' : 'Zero Division Error: Division / Modulo by zero.'
}

def get_valid_tokens():
    token_list = []
    for cat in VALID_TOKENS:
        for token in VALID_TOKENS[cat]:
            token_list.append(token)
    return token_list

def get_invalid_tokens(program_split):
    invalid_tokens = []
    valid_tokens = get_valid_tokens()

    for token in program_split:
        if token.upper() not in valid_tokens:
            try:
                int(token)
            except ValueError:
                invalid_tokens.append(token)
    return invalid_tokens

def is_valid_operation(token, stack):
    if stack and stack[-1] == 0 and token in ['DIV', 'REMAINDER']:
        return False
    if token in VALID_TOKENS['stack_dependant'] and not stack:
        return False
    return True

def get_invalid_operation(stack):
    if not stack:
        return 'stack'
    return 'zero_div'

def display_error_msg(error, token_list=None):
    if token_list:
        print(f'{ERROR_MSGS['token']}{', '.join(token_list)}.')
    else:
        print(ERROR_MSGS[error])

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
    program_list = program.split()

    invalid_tokens = get_invalid_tokens(program_list)

    if invalid_tokens:
        display_error_msg('token', invalid_tokens)
        return 'Error'
    else:
        for token in program_list:
            if is_valid_operation(token, stack):
                register = perform_operation(token, stack, register)
            else:
                error = get_invalid_operation(stack)
                display_error_msg(error)
                return 'Error'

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