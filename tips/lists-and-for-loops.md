# Python tip: lists and `for` loops

A list holds multiple values in one variable, written with square brackets `[]`.

## Everyday list tools
- **Create an empty list**: `history = []` (put it *above* a `while` loop so it doesn't reset every turn).
- **Add an item to the end**: `history.append("2 + 3 = 5")`
- **Count how many items are in a list**: `len(history)` (`len` is short for length, always lowercase).
- **Check if a list is empty**: `if len(history) == 0:`
- **Wipe a list clean**: `history.clear()`

## Printing a list cleanly with a `for` loop
`print(history)` shows raw brackets and quotes like `['2 + 3 = 5']`. A `for` loop walks through the list one item at a time so each entry prints on its own line:

```python
if len(history) == 0:
  print("You have no history")
else:
  for item in history:
    print(item)
```
