Questions to answer in your own words:

1. For a list of 1,000 items, what is the maximum number of items find_value may check? Why?
a. For a list of 1,000 items, find_value may check at most 1,000 items.
2. Which function is O(1) and which is O(n)?
a.O(1): Direct index access, e.g. lst[i] — retrieving (or setting) an element by its position takes constant time regardless of list size.
O(n): find_value (linear/sequential search) — it may have to scan every element, so the work grows proportionally with the list length.

