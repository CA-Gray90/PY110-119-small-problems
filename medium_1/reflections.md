# Reflections on PY110 Medium Exercises
## Rotation 1
-   Fairly straight forward, but I missed one crucial point, that an empty input list
should result in return a *new* empty list, not the same one.
-   Read the questions more carefully to understand the explicit output requirements

## Rotation 2
-   Once again fairly straight forward but more efficient solutions were available once I looked at 
the LS solution and students solutions.
-   Made an assumption that I had to use a list to rotate an element when I could just do it with a string
-   Other students had used a list and list methods to 'rotate' the required elements
-   NOTES: slicing an empty list returns an empty list, slicing on an empty string returns an empty string (but the same object, due to interning)

## Rotation 3
- Fairly straight forward having done the previous exercises
- Some students found simpler solutions that didn't involve using the helper functions
    - One involved using list methods
    - Another involved using string slicing
    - Wrote solutions using both techniques without looking too closely at other studnets solutions

- Always need to push myself to think beyond what I've already done but i find it hard to look beyond my current solution or outside of its logic 
once ive completed it

## Stack Register
- Difficult

- Fairly difficult. Took me a long time, especially when trying to do the further exploration with error checking, 3+ hrs
- Went about the error checking using LBYL method but more appropriate was EAFP using try/except statements and catching the
appropriate errors
- Ended up writing a mini program basically trying to seperate the concerns
- Might be good revisit this problem and have a 2nd crack. Treat it like a mini project and 
seperate the concerns into functions, write up a good PEDAC and flowchart

## Word to Digit
- Medium difficulty

- Straight forward solution using a dict to match int with eng word
- Further exploration introduced using import string, string.punctuation which
returns a string of all the punctuation marks

## Is it Prime?
- Medium difficult

- My solution was very slow, I struggle a bit with the math problems
- Thinking about efficiency is important, how we can optimize the search etc
- Perhaps if I had walked through the examples a little more thoroughly I would
have realised that the square root of a number is the largest divisor of that number
and there is no need to continue to search
- Might be good to brush up on maths a little

## Fibonacci Procedural:
- Medium difficulty

- I had encountered a problem like this before, so I had a solution in mind already
- LS had a similar solution but leveraged simultaneous assignment to avoid the use of one more variable like my solution had

## Fibonacci Recursive:
- Medium difficulty

- Introduction to recursive functions. Hard to wrap my head around with more complicated functions
- Simple recursion easy enough to understand with this fibonacci sequence fairly straightforward once the PEDAC was fleshed out

## Fibonacci Memoization:
- Hard difficulty

- A fair bit harder to come up with the solution. I figured out a solution that wasn't quite correct but still worked
- I didn't fully understand what was going on and it required a lot of step by step walkthroughs to figure it out
- A difficult concept to grasp, havn't fully grasped recursion and memoization. 
- Memoization is where you store computed data in a lookup for future reference so that it won't have to be calculated
from scratch again

## Fibonacci number location:
- Medium difficulty

- Had issues with recursion depth and other errors when trying to incorporate my previous functions
- Created a solution that used a lot of helepr functions and a look up table (memoization) but ultimately a simpler solution was
necessary. But it was a working solution
- Final solution I arrived at was with help from looking at the LS solution and LSBot hints
- Sometimes I need to think if there is a more straightforward way to approach a problem rather than thinking in terms of
how many helper functions I can use