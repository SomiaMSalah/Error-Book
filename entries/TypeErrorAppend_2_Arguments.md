# TypeError: list.append() takes exactly one argument

## Problem
### Opening an entry page crashed with TypeError: list.append() takes exactly one argument (2 given).

## Cause
### I passed two separate values to append():
##  ``` scored.append(len(shared), other). ```
### The method accepts only one item per call.

## Solution
### I wrapped both values in one pair (a tuple) by adding an inner set of parentheses:

##  ``` scored.append((len(shared), other)) ```
## Lesson
### When a function needs one item but I have two values, group them in a tuple first.