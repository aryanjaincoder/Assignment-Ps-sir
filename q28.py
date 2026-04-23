import pandas as pd

# Creating a sample CSV first
data = {'Name': ['A', 'B', 'C'], 'Score': [80, 90, 85]}
df_sample = pd.DataFrame(data)
df_sample.to_csv("data.csv", index=False)

# Reading and Analysis
df = pd.read_csv("data.csv")
print("Dataframe Head:\n", df.head())
print("\nDescription:\n", df.describe())
