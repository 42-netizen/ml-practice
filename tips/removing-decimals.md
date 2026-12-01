# Python tip: getting rid of decimals

- `int()` instead of `float()` for input: `num1 = int(input("First number: "))`. Whole numbers only; typing `2.5` gives an error.
- `int(addition)` cuts off the decimal part: `int(20.0)` → `20`, but `int(4.9)` → `4` (no rounding).
- `round(addition)` rounds to the nearest whole number: `4.6` → `5`.
- `:.0f` in an f-string hides decimals only when printing:
  `print(f"{num1:.0f} + {num2:.0f} = {addition:.0f}")`
- `:g` in an f-string shows `20` for `20.0` but keeps `2.5` as `2.5`: `{addition:g}`

**For a calculator:** keep `float()` for input, and use `:.0f` or `:g` when printing.
