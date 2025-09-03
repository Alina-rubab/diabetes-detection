import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Dataset load karna
data = pd.read_csv("diabetes.csv")

# Basic info
print("Dataset Info:")
print(data.info())

print("\nMissing values in each column:")
print(data.isnull().sum())

print("\nDescriptive Statistics:")
print(data.describe())

# Graphs
# 1. Outcome (0 = No Diabetes, 1 = Diabetes) count
sns.countplot(x='Outcome', data=data)
plt.title("Diabetes Count (0 = No, 1 = Yes)")
plt.show()

# 2. Glucose distribution by Outcome
sns.boxplot(x='Outcome', y='Glucose', data=data)
plt.title("Glucose Levels vs Diabetes")
plt.show()

# 3. Age distribution
sns.histplot(data['Age'], bins=30, kde=True)
plt.title("Age Distribution")
plt.show()
