P:
Write a function that takes two sorted lists as arguments and returns a new
list that contains all the elements from both input lists in ascending sorted
order. You may assume that the lists contain either all integer values or all
string values.

I:
- two SORTED lists

O:
- new list contains all elements from both input lists in ascending sorted order

RULES:
Ex:
- Two input lists are sorted already
- return NEW sorted list with all eleemnts
- lists will contain all ints or all strings
- Cannot provide a solution that requires sorting a merged list
- Must build the result list one element at a time in correct order
- DO not mutate the input lists

IM:
- lists may be of different lengths

E:
[1, 5, 9], [2, 6, 8] ->  both lists are sorted already
[1], [2] -> 1, 2 -> [1, 2]
5, 6 -> 5, 6     -> [1, 2, 5, 6]
9, 8 -> 8, 9 -----> [1, 2, 5, 6, 8, 9]

All of these examples should print True:

print(merge([1, 5, 9], [2, 6, 8]) == [1, 2, 5, 6, 8, 9])
print(merge([1, 1, 3], [2, 2]) == [1, 1, 2, 2, 3])
print(merge([], [1, 4, 5]) == [1, 4, 5])
print(merge([1, 4, 5], []) == [1, 4, 5])

names1 = ['Alice', 'Kim', 'Pete', 'Sue']
names2 = ['Bonnie', 'Rachel', 'Tyler']
names_expected = ['Alice', 'Bonnie', 'Kim', 'Pete',
                  'Rachel', 'Sue', 'Tyler']
print(merge(names1, names2) == names_expected)

D/s: 
list

Notes:

A:
1. Make copies of the input lists
2. Compare the first elements of the list copies:
3. Put the smaller value into a new list, or first if equal
4. Remove that value from the lsit copy
5. Repeat step 2
6. Continue until one list is empty -> remaining must be appended to end of result list 
(These remaining elements will always be greater than those in the result list)

E:
[1, 3, 4], [2, 5, 7]
1 < 2 --------------> [1]
[3, 4], [2, 5, 7]
3 > 2 --------------> [1, 2]
[3, 4], [5, 7]
3 < 7 --------------> [1, 2, 3]
[4], [5, 7]
4 < 5 --------------> [1, 2, 3, 4]
[], [5, 7] ------------> [1, 2, 3, 4] + [5, 7]

result:
[1, 2, 3, 4, 5, 7]

[1, 1], [1, 2, 5]
1 <= 1          --> [1]
[1], [1, 2, 5]
1 <= 1          --> [1, 1]
[], [1, 2, 5]   --> [1, 1] + [1, 2, 5]

result:
[1, 1, 1, 2, 5]