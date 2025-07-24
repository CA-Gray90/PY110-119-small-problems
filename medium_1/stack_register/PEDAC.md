# Stack and Register Mini lang 
## P:
Problem statement:
Write a function that implements a miniature stack-and-register-based programming language that has the following commands (also called operations or tokens):

    n: Place an integer value, n, in the register. Do not modify the stack.
    PUSH : Push the current register value onto the stack. Leave the value in the register.
    ADD : Pop a value from the stack and add it to the register value, storing the result in the register.
    SUB : Pop a value from the stack and subtract it from the register value, storing the result in the register.
    MULT : Pop a value from the stack and multiply it by the register value, storing the result in the register.
    DIV : Pop a value from the stack and divide the register value by the popped stack value, storing the integer result back in the register.
    REMAINDER : Pop a value from the stack and divide the register value by the popped stack value, storing the integer remainder of the division back in the register.
    POP : Remove the topmost item from the stack and place it in the register.
    PRINT : Print the register value.

RULES:
Explicit:
- All operations are integer operations (important with DIV and REMAINDER)
- 'Programs' will be supplied to the function using string arguments consisting of commands or 'tokens'
- Function may assume that all arguments will be valid arguments
- Initialize stack and register values to '[]' and '0' respectively

## E
minilang('PRINT')
0

minilang('5 PUSH 3 MULT PRINT')
15

minilang('5 PRINT PUSH 3 PRINT ADD PRINT')
5
3
8

## D
Stack is a list, register is an integer with the initial value of 0
A dict for the various commands? or match /case?

## A
1. Split the string of commands into a list of individual words/commands
2. Iterate through this list:
    - For each 'command' perform the appropriate operation
    - continue till program has iterated through all commands

