def leading_substrings(s):
    return [s[:idx + 1] for idx in range(len(s))]

def substrings(s):
    substring_list = []
    for idx in range(len(s)):
        substring_list.extend(leading_substrings(s[idx:]))
    
    return substring_list

# Refactored:
def substrings(s):
    return [substring for idx in range(len(s)) # Outer loop, 'substring' is the return expression
                    for substring in leading_substrings(s[idx:])] # inner loop to get value that will be used in the return expression

# Test Cases:
expected_result = [
    "a", "ab", "abc", "abcd", "abcde",
    "b", "bc", "bcd", "bcde",
    "c", "cd", "cde",
    "d", "de",
    "e",
]

print(substrings('abcde') == expected_result)  # True