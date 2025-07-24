# Reflections on PY110-119 Small Problems Easy 5

## 1 - Invert Dictionary
- Fairly straight forward when I used PEDAC to walk through the problem. 
- Might have struggled if I did not work through PEDAC properly.
- Could refactor it into a single line but I first wrote the code in a more explicit
fashion

## 2 - Retain specific Keys
- Easy
- 2nd time attempting this problem. First time was using a very explicit method
2nd time round i used a dict comprehension to do the job
- Comprehension builds new dict (As req) and can filter for specific keys (as req from the lsit given)
- My solution doesn't check first for the existence of key in dict
- Think of potential errors with inputs etc

## 3 - Delete Vowels
- Fairly straight forward
- 2nd time attempting the problem, first time was part of group study
- string manipulation, remember - str methods will always return a new string
- could produce a comprehension single line as a final refactored version
- think 'building' up strings when needing to do complex string modifications

## - How long are you?
- Fairly easy
- 2nd attempt
- calling .split() on an empty string returns an empty list
- used a helper function but not so necessary as it was so simple, but good practice
to think about helper functions

## - List element manipulation
- fairly easy
- 2nd attempt
- Used zip() which produces a list of tuples containing a single element from each
iterable passed to it as argument.
- Using zip allows us to group together the corresponding elements

## - Sum of sums
- fairly straightforwad
- the difference between my solution and LS is optimization and efficiency. 
- My solution creates an interim list of leading subsequences which can increase compute time dramatically
- LS solution uses a running total which iterates through list only once and doesnt create any interim lists
- LS solution gets and adds appropriate values as needed
- My solution is very literal and reads easier
- Came up with second solution which was similar to LS solution and more efficient than first solution
- How can I avoid doing recalculations that I have already done? sum() starts from scratch everytime I call it

## - Sum of Digits