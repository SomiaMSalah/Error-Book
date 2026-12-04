# HTML code is visible on the page.

## Cause: 
### Django is escaping variables.

## Solution:
### Use a safe filter and clean the content with safe_mode. 