# PEDAC - Matching Parenthesis

## Problem Statement:
Write a function that takes a string as an argument and returns True if all
parentheses in the string are properly balanced, False otherwise.
To be properly balanced, parentheses must occur in matching '(' and ')' pairs.

Input:
- a string, alpha chars and parenthesis

Output:
- Boolean

RULES:
Explicit:
- To be properly balanced, parenthesis must occur in matching pairs '(' & ')'

Implicit:
- There are only alphabetical characters and parenthesis in the string
- The string can have nested parenthesis

## E

## D

A way to keep track of opening parenthesis and a closing parethesis to match

## A
- Initialize a new list
- 
1. LOOP: Iterate through the string
    - If we encounter a bracket, add it to the list
2. LOOP: Iterate through the list:
    - If we encounter an '(' and the next char is a ')':
        - remove both from the list
        - Start from the beginning of the list again
    - If we have gone through the list without any modifications, terminate loop
3. Finally, return True if the list is empty, False otherwise