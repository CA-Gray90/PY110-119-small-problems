# Problem:
# Write a function that takes a string as an argument and returns True if all
# parentheses in the string are properly balanced, False otherwise.
# To be properly balanced, parentheses must occur in matching '(' and ')' pairs.

# def is_balanced(string):
#     pairs = {'(' : ')', '[' : ']', '{' : '}', '"' : '"', '\'' : '\''}

#     parentheses = [char for char in string
#                 if char in ['(', ')']]
    
#     while True:
#         has_match = False

#         for idx, p_char in enumerate(parentheses):
#             # Check if '(' has matching ')' and we are not checking outside index range:
#             if (p_char == '(' and idx != len(parentheses) - 1) \
#                     and parentheses[idx + 1] == ')':

#                 has_match = True
#                 # Remove the pair
#                 parentheses.pop(idx)
#                 parentheses.pop(idx)
#                 break
#         if not has_match:
#             break
    
#     return parentheses == []

def is_balanced(string):
    pairs = {'(' : ')', '[' : ']', '{' : '}', '"' : '"', '\'' : '\''}

    pairs_filtered = [char for char in string
                if char in pairs.keys() | pairs.values()] # Gives a set
    
    while True:
        has_match = False

        for idx, p_char in enumerate(pairs_filtered):
            # Check for matching pair and we are not checking outside index range:
            if (p_char in pairs.keys() and idx != len(pairs_filtered) - 1) \
                    and pairs_filtered[idx + 1] == pairs[p_char]:

                has_match = True
                # Remove the pair
                pairs_filtered.pop(idx)
                pairs_filtered.pop(idx)
                break
        if not has_match:
            break
    
    return pairs_filtered == []

# def is_balanced(string):
#     parenth_count = 0
#     for char in string:
#         if char == '(':
#             parenth_count += 1
#         elif char == ')':
#             parenth_count += -1
#         # If the count gets to -1 at any time during the loop, it returns False
#         if parenth_count < 0:
#             return False

#     return parenth_count == 0

# Test Cases:
print(is_balanced("What (is) this?") == True)        # True
print(is_balanced("What is) this?") == False)        # True
print(is_balanced("What (is this?") == False)        # True
print(is_balanced("((What) (is this))?") == True)    # True
print(is_balanced("((What)) (is this))?") == False)  # True
print(is_balanced("Hey!") == True)                   # True
print(is_balanced(")Hey!(") == False)                # True
print(is_balanced("What ((is))) up(") == False)      # True

print(is_balanced("{}") == True)
print(is_balanced("[]") == True)
print(is_balanced("()") == True)
print(is_balanced("{[({})]}") == True)
print(is_balanced("\"{[('')]}\"") == True) 
print(is_balanced("Hello [Python] (asdf).") == True)
print(is_balanced("{[()stacks]} are {kool[()]}") == True)
print(is_balanced("{[}]") == False)
print(is_balanced("({[})") == False)
print(is_balanced("][") == False)
print(is_balanced("'''") == False)
print(is_balanced("'\"'\"'") == False)