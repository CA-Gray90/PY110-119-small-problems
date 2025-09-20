def staggered_case(string):
    result = ''
    flag = True

    for idx in range(len(string)):
        char = string[idx]

        if char.isalpha():
            char = char.upper() if flag else char.lower()
            flag = not flag
        result += char

    return result

def staggered_case(string):
    result = ''
    custom_idx = 0

    for char in string:
        if char.isalpha():
            char = char.upper() if custom_idx % 2 == 0 else char.lower()
            custom_idx += 1
        result += char

    return result

string = 'I Love Launch School!'
result = "I lOvE lAuNcH sChOoL!"
print(staggered_case(string) == result)  # True

string = 'ALL_CAPS'
result = "AlL_cApS"
print(staggered_case(string) == result)  # True

string = 'ignore 77 the 4444 numbers'
result = "IgNoRe 77 ThE 4444 nUmBeRs"
print(staggered_case(string) == result)  # True

print(staggered_case('') == "")          # True