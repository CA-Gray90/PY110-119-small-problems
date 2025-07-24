# You have three lists representing student names, their test scores,
# and their final grades. Use zip() to create a report showing each student's information.

def display_report(students, scores, grades):
    for student, score, grade in zip(students, scores, grades):
        print(f'{student}: Test score: {score}, Final Grade: {grade}')

students = ['Alice', 'Bob', 'Charlie', 'Diana']
test_scores = [85, 92, 78, 88]
final_grades = ['B', 'A', 'C', 'B']

display_report(students, test_scores, final_grades)

# Your task: Create a formatted report like:
# Alice: Test Score 85, Final Grade B
# Bob: Test Score 92, Final Grade A
# etc.
