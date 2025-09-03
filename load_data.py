import pandas as pd

# CSV file load karna
data = pd.read_csv("diabetes.csv")

print("First 5 rows of dataset:")
print(data.head())

print("\nShape of dataset (rows, columns):", data.shape)
print("\nColumn Names:", data.columns.tolist())
