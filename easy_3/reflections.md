# Reflections on doing the exercises from PY110 easy 3
## 1 
After midnight pt 1
- Took a little work in the repl to figure out solution. Did a bit of hack and slash using the modulo operator
rather than logically figuring out a solution one step at a time. Could have broken it down a little better.
- If this was done infront of another person, it would have been obvious I was hacking my way to a solution
- Further exploration took a very long time to work out, reading docs etc then using chatgpt to get a solution
- Took a lot longer than expected, spend the good part of 2 hrs to do this 

## 2
After midnight pt 2
- Fairly straightforward once I had worked on the PEDAC
- Easy enough having done part 1
- Further exploration:
    - A little difficult again working with datetime objects and class etc
    - Dont fully understand what Im doing here. Reading docs is difficult.
    - NOTE: object attributes can be accessed. IE minutes of a datetime object
        - dt = datetime.datetime(1900, 0, 0, minute=59)
        - dt.minute # returns 59

## 3
Double Consonants pt 1
- Easy

## 4
Double Consonants pt 2:
    - Straight forward. Wrote out pseudocode to help
    - Made a mistake with using .isascii() first in which punctuation marks are ascii chars. Use .isalpha() instead
    - Other student solution used a helper function to first determine if a char was a consonant. Was a nice solution
        - If we look at the problem, it wanted us to:
            1st: Find the consonants
            2nd: double the consonants and leave anything else as is
        - rewrote the solution to use a helper function, like this solution much more

## 5
Reverse Number
    - Very easy

## 6
Counting up
    - Very easy, no pcode needed

## 7
swap name
    - fairly easy, but a lot of alternate solutions available, a lot of exploring to be had here. 

## 8
Sequence Count
    - Medium difficulty.
    - Fairly straight forward but I needed to make use of PEDAC to get my head around the problem
    - Once I had written out the PEDAC the solution came quickly but required some tweaking as it had a few errors at first
    - gradual refinement led me to a concise comprehension solution that mimiced the LS solution
    - Wrote an explanation of the solution for LS bot to review:
        - Suggestions from LS Bot; precise language, mention how edge cases are handled

## 9
Reverse List
    - Creating a function that mutates a list by reversing the elements
    - Used PSEUDOCODE rather than a PEDAC for the problem solving process
    - Took a few iterations of the solution to come up with a working solution. Rewrote the PCODE once
    - NOTE: usually a for loop can be used instead of a while loop to make the code a bit more concise
    - medium diffiulty

## 10
Matching parenthesis
    - Found it very difficult, couldn't come up with a solution for 1 hr. Very hard to come up with a good algorithm
    - Had a glance at the LS solution, needed help... did not write up a solution immediately and did not examine solution too closely. But got the gist.
    - Will atempt again at a later date.... 
    