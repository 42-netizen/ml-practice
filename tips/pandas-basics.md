# Python tip: pandas basics

pandas works with tables of data called **DataFrames**, with rows and columns like a spreadsheet.

## Make a DataFrame
```python
import pandas as pd

data = {
  "planet": ["Mercury", "Venus", "Earth", "Mars"],
  "distance": [36, 67, 93, 142]
}
df = pd.DataFrame(data)
```
Each dictionary key becomes a column. pandas numbers the rows 0, 1, 2, and so on.

## Work with a column
```python
df["distance"].mean()   # average of one column
df["distance"].max()    # highest value
```

## Filter rows
```python
df[df["distance"] > 80]   # only rows where distance is over 80
```
Unlike a plain NumPy array, the other columns stay lined up, so you can see which planets matched.

## Add a column
```python
df["round_trip"] = df["distance"] * 2
```
Works like adding a key to a dictionary, and fills every row at once.

## Sort
```python
df.sort_values("distance", ascending=False)   # largest first
```
The row numbers stay with their rows after sorting.

## Load a real file
```python
housing = pd.read_csv("/content/sample_data/california_housing_train.csv")
housing.head()    # first 5 rows
housing.shape     # (rows, columns), here (17000, 9)
```
If a wide table prints with a `\`, pandas just wrapped the extra columns onto the next lines.

## Watch for odd values
Every house value in this dataset is capped at 500,001, and 836 rows hit that cap. A suspiciously exact maximum is worth checking before training a model.

## Readable numbers
```python
print(f"High income: ${high['median_house_value'].mean():,.0f}")
```
`:,.0f` adds commas and drops decimals. Use single quotes inside the brackets when the f-string uses double quotes.
