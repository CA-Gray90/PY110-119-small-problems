# Work with sets and check for subset/superset relationships:

# Analyze a candidate's skills against job requirements and bonus skills.      
# Return a dictionary with:
# - 'qualified': True if candidate_skills is a superset of job_requirements, False otherwise
# - 'missing_skills': set of skills missing from candidate_skills to meet job_requirements
# - 'has_bonus': True if candidate has any bonus_skills, False otherwise
# - 'bonus_count': number of bonus skills the candidate has

def analyze_skills(job_reqs, candidate_skills, bonus_skills):
    candidate_bonus = bonus_skills.intersection(candidate_skills)
    
    return {
        'qualified' : candidate_skills.issuperset(job_reqs),
        'missing_skills' : job_reqs.difference(candidate_skills),
        'has_bonus' : len(candidate_bonus) > 0,
        'bonus_count' : len(candidate_bonus)
    }

# PCODE:
# return a dictionary with the following keys:
# 'qualified' : True if job_requirements.issuperset(job_requirements)
# 'missing_skills' : job_requirements.difference(candidate_skills)
# 'has_bonus' : True if bonus_skills has any elements else False
# 'bonus_count' : len(bonus_skills)

# Example:
candidate_skills = {'Python', 'HTML', 'SQL', 'JavaScript'}
job_requirements = {'Python', 'SQL'}
bonus_skills = {'React', 'Docker', 'JavaScript'}

print(analyze_skills(job_requirements, candidate_skills, bonus_skills))
# Expected output:
# {
#   'qualified': True,
#   'missing_skills': set(),
#   'has_bonus': True,
#   'bonus_count': 1
# }