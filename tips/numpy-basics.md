# Python tip: NumPy basics

NumPy works with lists of numbers called **arrays** and lets you run math, stats, and filters on the whole list at once without writing a `for` loop.

## Load NumPy and make an array
```python
import numpy as np

distances = np.array([36, 67, 93, 142])
```
- `import numpy as np` loads NumPy under the short name `np`.
- `np.array(...)` turns a regular Python list into a NumPy array.

## Math on every item at once
```python
print(distances * 2)  # [ 72 134 186 284]
```
You can do `+`, `-`, `*`, or `/` on an array and NumPy applies it to every number.

## Built-in stats
```python
print(distances.mean())  # 84.5 (average)
print(distances.min())   # 36 (lowest)
print(distances.max())   # 142 (highest)
```

## Filter by a condition
```python
print(distances[distances > 80])  # [ 93 142]
```
Putting a condition inside square brackets keeps only the numbers where that condition is true.
