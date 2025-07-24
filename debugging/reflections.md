# Reflections on Exercises: PY110 Debugging
Struggle to explain what is happening precisely even though in my head I see the problem.

## 4 Keycheck:
Fairly straight forward. Mainly about whether you can acess a key using dictionary key indexing. If the key
does not exist, this will return a KeyError.

## 5 Calander Event Check:
- Tricky as I didn't read the requirements properly. A problem of reversing the logic and rather simple realised

## 6 Mutable Default Arguments:
- Medium

- Tricky, walkthrough helped, but I remembered a point about mutable arguments since I had worked
through a similar problem with LSbot before
- Mutable default arguments are tricky because the function creates a single default argument
that it references if no value is passed for that argument
- Good explanation of what is happening according to LSbot. Using more precise checks 'if lst is None',
precise terminology, when a function is 'defined', rather than when a function is 'initialized'

## 7 Shadow
- Easy

- We've redefined the function `sum()` which is a built in function in Python. 
- Our function shadows the built in function and thus we cannot then call the built in function when we need it

## 8 Copy Issues:


## 9 Set Modifications
- Quite an interesting problem. Havn't encountered RunTimeError with changing the size of a set during iteration
- Apparantly Python is failry unique in that it raises an error when you change the size of a set or dict during iteration
    - I.e. You cant change the size of a set or dictionary while iterating over it.
- TOok a while to come up with a solution, since I knew that sets are unordered and the members that you access with `.pop()` can
be arbitrary.
- LS solution used a set comprehension to filter out members and return a new set, mine mutates the original
- Does iterating through a set guarantee you only see each member once?

## List Deduplication
- Quite easy, but had to rewrite most of the code.
- Used a set to check for 'seen' values and then another list to place unique values in