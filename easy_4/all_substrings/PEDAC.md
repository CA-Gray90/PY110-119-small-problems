# PEDAC - All Substrings - Easy 4
## P
Write a function that returns a list of all substrings of a string. 
Order the returned list by where in the string the substring begins. 
This means that all substrings that start at index position 0 should come first,
then all substrings that start at index position 1, and so on. Since multiple
substrings will occur at each position, return the substrings at a given index from shortest to longest.

## E
expected_result = [
    "a", "ab", "abc", "abcd", "abcde",
    "b", "bc", "bcd", "bcde",
    "c", "cd", "cde",
    "d", "de",
    "e",
]

print(substrings('abcde') == expected_result)  # True

## D
- Building up a list of substrings

## A
High Level
- for each character in the string, get all the possible substrings starting with that character
- populate a list with those substrings
- return that list

PCODE:
- LOOP:
    - for each char in string:
        - get each substring starting from that string
        - append it to a list
        - continue for each char in string

- return that list

Getting all leading substrings from a string:
- get a slice of the string with just the first character
- append it to list
- expand the slice to include the next character
- append it to the list
- continue till you get all the substrings
- return the list