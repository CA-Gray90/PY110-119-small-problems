def leading_substrings(s):
    return [s[:idx + 1] for idx in range(len(s))]

def substrings(s):
    substring_list = []
    for idx in range(len(s)):
        substring_list.extend(leading_substrings(s[idx:]))
    
    return substring_list

def is_palindrome(word):
    return word == word[::-1] and len(word) > 1

def palindromes(string):
    substring_list = substrings(string)

    return [subs for subs in substring_list 
            if is_palindrome(subs)]

# Test CAses:
print(palindromes('abcd') == [])                  # True
print(palindromes('madam') == ['madam', 'ada'])   # True

print(palindromes('hello-madam-did-madam-goodbye') ==
                  [
                      'll', '-madam-', '-madam-did-madam-',
                      'madam', 'madam-did-madam', 'ada',
                      'adam-did-mada', 'dam-did-mad',
                      'am-did-ma', 'm-did-m', '-did-',
                      'did', '-madam-', 'madam', 'ada', 'oo',
                  ])    # True

print(palindromes('knitting cassettes') ==
                  [
                      'nittin', 'itti', 'tt', 'ss',
                      'settes', 'ette', 'tt',
                  ])    # True