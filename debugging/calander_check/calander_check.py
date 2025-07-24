events = {
    "2023-08-13": ["Python debugging exercises"],
    "2023-08-14": ["Read 'Automate the Boring Stuff'"],
    "2023-08-15": ["Webinar: Python for Data Science"],
}

def is_date_available(date):
    if date in events:
        return True

    return False

print(is_date_available("2023-08-14"))  # should return False
print(is_date_available("2023-08-16"))  # should return True

# Intent:
# Check whether a specific date is available out of a list of events

# Line by Line:
# 1 - variable 'events' assign to dictionary with dates as keys and lists of strings as value
# 7 - func def, 1 arg; param name 'date'
# 8 - if statement: check whether 'date' in 'events'
# 9 - return True
# 11 - Return False

# Output as is:
# True, False
# Bug: 
# Returning the wrong Boolean value. If the date exists within 'events' we want it to return `False`
# Else return `True`

# Solution:
def is_date_available(date):
    return date not in events

print(is_date_available("2023-08-14"))  # should return False
print(is_date_available("2023-08-16"))  # should return True