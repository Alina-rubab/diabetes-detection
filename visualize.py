# visualize.py
# Purpose: Visualize Diabetes Dataset for better understanding

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("diabetes.csv")

# 1️⃣ Histogram for each column
data.hist(figsize=(12,10), color='skyblue', edgecolor='black')
plt.suptitle("Feature Distribution", fontsize=16)
plt.show()

# 2️⃣ Correlation Heatmap
plt.figure(figsize=(10,8))
sns.heatmap(data.corr(), annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap", fontsize=16)
plt.show()

# 3️⃣ Countplot for Outcome
plt.figure(figsize=(6,4))
sns.countplot(x="Outcome", data=data, palette="Set2")
plt.title("Diabetes Outcome Count", fontsize=14)
plt.show()

# 4️⃣ Scatter plot: Glucose vs BMI colored by Outcome
plt.figure(figsize=(8,6))
sns.scatterplot(x="Glucose", y="BMI", hue="Outcome", data=data, palette="Set1")
plt.title("Glucose vs BMI by Outcome", fontsize=14)
plt.show()
