'''
You have a function calculate_average that accepts multiple numeric arguments 
and returns their average:
'''
def calculate_average(*numbers):
    return sum(numbers) / len(numbers)

'''
Use the unary * operator to call calculate_average with each list of scores and
print the average for each subject:
'''

math_scores = [85, 92, 78, 96]
english_scores = [88, 91, 85]
science_scores = [92, 89, 94, 87, 91]

all_scores = [math_scores, english_scores, science_scores]
subjects = ('Math', 'English', 'Science')

for subject, scores in zip(subjects, all_scores):
    print(f'{subject} average: {calculate_average(*scores)}')

# print(f'{calculate_average(*math_scores)}')
# print(f'{calculate_average(*english_scores)}')
# print(f'{calculate_average(*science_scores)}')


# Expected Output​:
# Math average: 87.75
# English average: 88.0
# Science average: 90.6
