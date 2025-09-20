'''
Problem:
Write a function that takes a string and returns a dictionary containing the
following three properties:

    the percentage of characters in the string that are lowercase letters
    the percentage of characters that are uppercase letters
    the percentage of characters that are neither

All three percentages should be returned as strings whose numeric values lie
between "0.00" and "100.00", respectively. Each value should be rounded to two
decimal points.

You may assume that the string will always contain at least one character.

I:
- string
O:
- dict containing:
    - % of chars in string that are lowercase
    - % of chars that are upppercase
    - % of chars that are neither

RULES:
Ex:
- All percentages should be returned as strings rounded to 2 decimal places
- percentage = 0.00 - 100.00
- string arg will alwasy contain one char

Im:
- neither case includes spaces and digits, puncs etc

Qs:

Examples:

D/S:
populating a dict

Notes:
- perform checks: .islower(), isupper()
- working out percentage
    - (number of chars / total of chars) * 100

- formatting: f'{number:.2f}'
- herlper func for percentage
    - takes total and part number

A:
1. Iterate through the chars in the string
2. if the character is lowercase, increment a counter for lower case chars
3. If the char is uppcase, incremenet a counter for upper case chars
4. if the char is neither, incremenet a counter for niether
5. Once we have completed the iteration through the string, calculate percentages for 
each of the counter results
6. Put those results into a dict with the appropirate key names and correct formatting
'''