# A developer is trying to remove duplicates from a list. They use a set for
# deduplication, but the order of elements is lost. How can we preserve the order?

# data = [4, 2, 4, 2, 1, 3, 2, 3, 2, 4, 3]
# unique_data = list(set(data))
# print(unique_data == [4, 2, 1, 3]) # order not guaranteed

'''
Intent:
Remove duplicates from a list

Line by line:
1. Initialize a list with numbers and some duplicates
2. Assign 'unique_data' to a list constructed from a set with data passed to it
3. print output (order of elements not guaranteed)

Output as is:
- order of output not guaranteed

Intended output:
- Keep same order: [4, 2, 1, 3]

Bug:
- Using set() to get rid of duplicates is efficient but does not guarantee order

Solution Algorithm:
1. iterate through thje list of elements
2. check whether we have 'seen' the element before.
4. If we have seen it, skip it, if not add it to a new list
5. return this new list
'''
# Solution Code:

data = [4, 2, 4, 2, 1, 3, 2, 3, 2, 4, 3]

seen = set()
unique_data = []

for ele in data:
    if ele not in seen:
        unique_data.append(ele)
        seen.add(ele)

print(unique_data == [4, 2, 1, 3]) # order not guaranteed