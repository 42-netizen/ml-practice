# Python tip: indentation and loops

Python uses indentation (spaces at the start of a line) to decide which lines belong to which block.

## The rules
- Every line inside `while True:`, `if`, `try`, or `except` is indented one level more than that line.
- Lines that belong together must start with **exactly the same number of spaces**.
- Pick one size (2 or 4 spaces) and use it everywhere. Mixing them causes errors.

## Common errors
- **`break` outside loop**: your `break` isn't indented under `while True:`.
- **`IndentationError: unindent does not match any outer indentation level`**: a line has a different number of spaces than the lines it should line up with. Go to the line number in the error and match its spaces to its neighbors.
- **Loop only repeats the first question**: the rest of the code starts at the left edge, so it's outside the loop. Indent it under `while True:`.

## Handy loop tools
- `while True:` repeats forever.
- `break` stops the loop (for example when the user types `quit`).
- `continue` jumps back to the top of the loop (for example after bad input).
- `try` / `except ValueError:` catches a crash, like typing "car" when a number is expected.

## Example
```python
import math
while True:
  choice = input("addition, ..., power, or quit? ").lower().strip()
  if choice == "quit":
    break
  try:
    num1 = float(input("What is your first number? "))
    if choice != "square root":
      num2 = float(input("What is your second number? "))
  except ValueError:
    print("Numbers only please!")
    continue
  if choice == "addition":
    print(f"Answer = {num1 + num2:g}")
  # ...the other elif lines line up with this if
```

## Colab tip
Select several lines and press Tab to indent them, or Shift+Tab to un-indent.
