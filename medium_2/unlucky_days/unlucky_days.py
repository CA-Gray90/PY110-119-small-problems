import datetime

MONTHS = 12
FRIDAY = 4

def friday_the_13ths(year):
    counter = 0

    for month in range(1, MONTHS + 1):
        current_month = datetime.date(year, month, 13)
        if current_month.weekday() == FRIDAY:
            counter += 1

    return counter

print(friday_the_13ths(1986) == 1)      # True
print(friday_the_13ths(2015) == 3)      # True
print(friday_the_13ths(2017) == 2)      # True