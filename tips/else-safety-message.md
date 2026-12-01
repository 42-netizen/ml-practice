# Python tip: why have an `else` message?

```python
else:
    print("Please type addition or subtraction.")
```

That line is a safety net. It sits under `else`, so it only runs when the user types something that doesn't match any check (a typo, or something like "multiply").

- Without it, the program just ends silently and the user doesn't know what went wrong.
- With it, they get a clear hint about what to type.

Also: `print` must be lowercase. `Print` with a capital P gives an error.
