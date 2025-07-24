# Write a function that takes a string argument consisting of a first name,
# a space, and a last name. The function should return a new string consisting
# of the last name, a comma, a space, and the first name.
# May assume no middle names, suffixs etc

def swap_name(name):
    names = name.split()
    last = names[-1]
    return f'{last}, {' '.join(names[:-1])}'

print(swap_name('Joe Roberts') == "Roberts, Joe")   # True
print(swap_name('Karl Oskar Henriksson Ragvals')
                == "Ragvals, Karl Oskar Henriksson")  # True