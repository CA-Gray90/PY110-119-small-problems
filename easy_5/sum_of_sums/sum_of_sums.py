'''
Problem:
Write a function that takes a list of numbers and returns the sum of the sums
of each leading subsequence in that list. Examine the examples to see what we
mean. You may assume that the list always contains at least one number.

I:
- list of numbers

O:
- integer

RULES:
Ex:
- list always contains at least 1 number
- leading subsequences -> 1st num, 1st + 2nd, 1st + 2nd + 3rd, etc
- final sum returned is sum of all leading subsequences

Im:
- 1st num is first subsequence
- all elements in list is also a subsequence

Qs:

Examples:
[1, 2, 3] -> sub_seq -> (1), (1, 2), (1, 2, 3)
sum of sub_seq -> (1), (3), (6)
sum of sums -> 10

D/S:
list manipulation
final result is an int

Notes:
- helper func to get subsequences?
    - slicing?
- use sum()

A:
1. get the leading subsequences of the list
2. for each leading subsequence, get the sum of the numbers in the lists
3. get the total sum of all summed subsequences
4. return the total

STEP 1:
    - get the first element as a list, put it into a new list
    - get the first + next element as a list, put it into a new list
    - continue till we reach the final element

'''

def leading_subsequences(lst):
    return [lst[:i + 1] for i in range(len(lst))]

def sum_of_sums(lst):
    return sum(sum(num_list) for num_list in leading_subsequences(lst))

# Procedural solution?

def sum_of_sums(lst): # [3, 5, 2]
    total = 0 # 21
    for i in range(len(lst)): # i -> 2
        total += sum(lst[:i + 1]) # 10
    
    return total

# Test Cases:
print(sum_of_sums([3, 5, 2]) == 21)               # True
# (3) + (3 + 5) + (3 + 5 + 2) --> 21

print(sum_of_sums([1, 5, 7, 3]) == 36)            # True
# (1) + (1 + 5) + (1 + 5 + 7) + (1 + 5 + 7 + 3) --> 36

print(sum_of_sums([1, 2, 3, 4, 5]) == 35)         # True
# (1) + (1+2) + (1+2+3) + (1+2+3+4) + (1+2+3+4+5) --> 35

print(sum_of_sums([4]) == 4)                      # True