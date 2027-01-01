import pandas as pd

# Part 1: a small planets table
data = {
  "planet": ["Mercury", "Venus", "Earth", "Mars"],
  "distance": [36, 67, 93, 142]
}

df = pd.DataFrame(data)
print(df)
print(df["distance"].mean())
print(df[df["distance"] > 80])

df["round_trip"] = df["distance"] * 2
print(df)
print(df.sort_values("distance", ascending=False))

# Part 2: real data from Colab's sample California housing file
housing = pd.read_csv("/content/sample_data/california_housing_train.csv")
print(housing.head())
print(housing.shape)

print(housing["median_house_value"].mean())
print(housing["median_house_value"].max())

capped = housing[housing["median_house_value"] >= 500001]
print(len(capped))

high = housing[housing["median_income"] > 5]
low = housing[housing["median_income"] < 3]
print(f"High income: ${high['median_house_value'].mean():,.0f}")
print(f"Low income: ${low['median_house_value'].mean():,.0f}")
