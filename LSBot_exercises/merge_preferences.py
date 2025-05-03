# Combine two dictionaries using the merge operator with the user_pref taking
# precedence when there is a conflict. Use the python 3.9 '|' merge operator.

def merge_preferences(user_prefs, default_prefs):
    return default_prefs | user_prefs

# Example:
user_prefs = {'theme': 'dark', 'notifications': False}
default_prefs = {'theme': 'light', 'notifications': True, 'language': 'English'}

print(merge_preferences(user_prefs, default_prefs))
# Expected output: {'theme': 'dark', 'notifications': False, 'language': 'English'}