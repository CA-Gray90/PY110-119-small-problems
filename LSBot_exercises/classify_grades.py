'''
Problem:
Write a function called classify_grades that takes a list of numerical grades
(0-100) and returns a list of grade classifications

grade classifcations:
•   90-100: "A"
•   80-89: "B"
•   70-79: "C"
•   60-69: "D"
•   Below 60: "F"

I: list of grades as integers
O: List of grade classifications as strings "A", "B" etc..

RULES:
Ex:
- grades must be classed as above
- return a list
- input list will contain intgers as grades
- positive integers
- empty list returns empty list

Im:
- maintain the order of grades
- grades are inclusive : 90-100 means 90 >= grade <= 100

Qs:

Examples:
[95, 87, 72] -> [A, B, C]

D/S:
- list

Notes:
- helper function to return grade
- appending

A:
High Level
1. iterate through our grades
2. for each grade (number) get the appropriate letter grade
3. append this letter to a new list
4. repeat for all number grades

2. helper func:
- expect an int - 0 - 100
- return appropriate grade by comparing grade to set of grades
- if statements
'''

def get_grade(grade):
    if 90 <= grade <= 100:
        return 'A'
    elif 80 <= grade <= 89:
        return 'B'
    elif 70 <= grade <= 79:
        return 'C'
    elif 60 <= grade <= 69:
        return 'D'
    else:
        return 'F'

def classify_grades(grades):
    return [get_grade(grade) for grade in grades]


# Test cases
print(classify_grades([95, 87, 72, 64, 58, 91, 76]))
# Expected output: ['A', 'B', 'C', 'D', 'F', 'A', 'C']

print(classify_grades([100, 0, 85, 75, 65]))
# Expected output: ['A', 'F', 'B', 'C', 'D']

print(classify_grades([]))
# Expected output: []