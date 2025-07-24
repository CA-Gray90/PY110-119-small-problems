# Reflections on Coding Problems from PY110 - 119 - Easy 4
## 1 - Alphabetical numbers
- Easy

- Fairly straight forwad. Used a dictionary to associate ints with appropriate word (as a string)
- LS solution used a list for the same purpose since the list implicitly ordered starting
from index 0. 
    for example: 
        num_words = ['zero', 'one', 'two']
        integer = 0
        num_words[integer] -> 'zero'
        integer = 1
        num_words[integer] -> 'one'

- PEDAC Algorithm should start more higher level and abstract. Don't go to PCODE 
immediately, start abstract and high level first

- Used Chatgpt to save time on the rote work (coding the dict). Good basic use case
for using Chatgtp or an LLM for coding at my level

## 2 - Merge Sets
- Very Easy

- Very straight forward, easy. Used both `.union()` method and `|` operator

## 3

## 4 - Arrange a dictionary
- Did this as part of a study session involving live coding infront of peers
- Easy to Medium difficulty

- Didn't read the question properly, or examine the examples properly to understand the problem.
- Had to double check the docs on `sorted()`. 
    - `sorted()` returns a *list* containing the sorted elements of the iterable passed to it as argument
    - passing a dict to `sorted()` returns a list of the keys
    - You can pass methods as well as functions to `sorted()` as the key argument
        e.g: What I ended up doing was - 
            def order_by_value(d):
                return sorted(d, key=d.get)

- Mainly - reading question properly, examining the inputs and especially outputs carefully 
to see what is required by looking at the test cases

## 5

## 6 - Leading Substrings
- Did this as part of a study session with live coding
- Medium difficulty

- PEDAC could be improved; start abstract and high level when writing out the algorithm, then get down to PCODE if required
- Going through the PEDAC process helped significantly with finding a solution, I also had some exposure to a similar problem before
- After reflection and attempting the problem again without peers, came up with a different solution involving index slicing. 
- This lead to a comprehension solution which was much more Pythonic and idiomatic.

## 7 - All Substrings
- Medium difficulty

- Was fairly straight forward having done the previous exercise. Reused the function `leading_substrings()`
- Refactoring was difficult, trying to refactor to using nested comprehensions
- Needed to refresh memory on nested comprehensions

e.g:
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
*Syntax*
flattened_list = `output expression - do something with item` for `inner_list` in `outer list`
                                                                if `condition`
                                                                for `item` in `inner_list`
                                                                if `condition`

flattened_list = [num for inner_list in matrix for num in inner_list]
print(flattened_list) # [1, 2, 3, 4, 5, 6, 7, 8, 9]

## 8 - Palidromic Substrings
- Easy

- Was fairly straightforward since we had alraedy broken the problem down into 
smaller problems in the previous exercises
- Functions all do one job which helps build up the main function
- Learning how to breakdown a problem into smaller problems is an important skill
- turning those smaller problems into functions that can do a job allowing you to focus on the bigger picture

