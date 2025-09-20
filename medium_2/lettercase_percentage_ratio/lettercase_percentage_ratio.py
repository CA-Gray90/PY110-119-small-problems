def percentage(part, total):
    percentage = (part / total) * 100
    return f'{percentage:.2f}'

def letter_percentages(s):
    lower_count = 0
    upper_count = 0
    neither_count = 0
    total_chars = len(s)

    for char in s:
        if char.islower():
            lower_count += 1
        elif char.isupper():
            upper_count += 1
        else:
            neither_count += 1
    
    return {
        'lowercase' : percentage(lower_count, total_chars),
        'uppercase' : percentage(upper_count, total_chars),
        'neither' : percentage(neither_count, total_chars)
    }

# Test cases:
expected_result = {
    'lowercase': "50.00",
    'uppercase': "10.00",
    'neither': "40.00",
}
print(letter_percentages('abCdef 123') == expected_result)

expected_result = {
    'lowercase': "37.50",
    'uppercase': "37.50",
    'neither': "25.00",
}
print(letter_percentages('AbCd +Ef') == expected_result)

expected_result = {
    'lowercase': "0.00",
    'uppercase': "0.00",
    'neither': "100.00",
}
print(letter_percentages('123') == expected_result)