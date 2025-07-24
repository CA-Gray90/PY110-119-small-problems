# Problem Statement:

# Implement a function called grade_analyzer that takes three lists:
# student_names,
# assignment_scores (a list of lists where each inner list contains a student's scores),
# and weights (the weight of each assignment).
# 
# The function should return a dictionary where each key is a student name
# and each value is a dictionary containing:
# - 'average': the student's weighted average
# - 'letter_grade': the corresponding letter grade according to the scale:
#    -   90-100: 'A'
#    -   80-89: 'B'
#    -   70-79: 'C'
#    -   60-69: 'D'
#    -   0-59: 'F'

# PCODE:
# To get the weighted average, you multiply each score by its corresponding weight,
# then add the results together:
# - 95 * 0.4 + 85 * 0.3 + 75 * 0.3 = 86.0

# Create a list of tuples containing each corresponding element using zip()
# Initialize new dict
# Place the name (first ele) as key and value as a nested dict containing:
# - 'average' : weighted average
# - 'letter_grade' : letter grade as string e.g. 'A'

# To get letter grade:
# If grade >= 90: A, if grade >= 80: B, etc

def grade_analyzer(student_names, assignment_scores, weights):
    result = {}

    for name, scores in zip(student_names, assignment_scores):
        weighted_avg = sum([score * weight for score, weight in zip(scores, weights)])

        result[name] = {
            'average' : round(weighted_avg, 1),
            'letter_grade' : get_letter_grade(weighted_avg)
        }
    
    return result

def get_letter_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

# Example:
names = ['Alice', 'Bob', 'Charlie']
scores = [
    [95, 85, 75],  # Alice's scores
    [70, 80, 90],  # Bob's scores
    [60, 70, 80]   # Charlie's scores
]
weights = [0.4, 0.3, 0.3]  # 40%, 30%, 30%

result = grade_analyzer(names, scores, weights)
expected = {
    'Alice': {'average': 86.0, 'letter_grade': 'B'},
    'Bob': {'average': 79.0, 'letter_grade': 'C'},
    'Charlie': {'average': 69.0, 'letter_grade': 'D'}
}
print(result == expected)  # True