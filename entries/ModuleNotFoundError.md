# ModuleNotFoundError: No module named 'django'

## Problem:
### I ran a file and Python said it couldn't find Django.

## Reason:
### Django is installed in the virtual environment, but I ran the file while it wasn't activated, so Python searched the system's main Python library and couldn't find it.

## Solution: 
### ``` source ~/myenv/bin/activate ```