'''
P:
Some people believe that Fridays that fall on the 13th day of the month are
unlucky days. Write a function that takes a year as an argument and returns
the number of Friday the 13ths in that year.

I: 
- 4 digit integer representing a year

O:
- integer representing how many Friday the 13ths are in that year given

RULES:
Ex:
- Assume the year is greater than 1752
- Using the gregorian calendar
- Assum gregorian calendar in use for the foreseable future

E:
print(friday_the_13ths(1986) == 1)      # True
print(friday_the_13ths(2015) == 3)      # True
print(friday_the_13ths(2017) == 2)      # True

D/S:

Notes:
- Check Py docs to work with years and get dates

A:
1. Check if the year is after 1752, otherwise return Error message 
2. For the year given, get the months
3. For each month, check the 13th day. If it falls on a Friday, incremenet a counter
4. Once we have checked every month in the year, return the value of the counter


'''