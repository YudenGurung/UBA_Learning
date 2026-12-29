import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("./datasets/houses.csv")

print("Original Dataset:")
print(df.head())


print("\nDataset Shape:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()

df = df.fillna(df.median(numeric_only=True))

print("\nDataset after cleaning:")
print(df.isnull().sum())

print("Updated Dataset Shape:", df.shape)

print("\nEncoding:")
print("No categorical columns found. Encoding is not required.")

features = ["sqft", "bedrooms", "age", "bathrooms"]

X = df[features]
y = df["price"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LinearRegression()

model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nModel Evaluation:")

print("Mean Squared Error:", mse)
print("R2 Score:", r2)

df[features].hist(figsize=(12, 8), bins=20)

plt.suptitle("Distribution of House Features")

plt.tight_layout()

plt.savefig("./Task04/feature_distribution.png")

plt.show()

plt.figure(figsize=(8, 6))

correlation = df.corr(numeric_only=True)

sns.heatmap(correlation,annot=True,cmap="coolwarm",fmt=".2f")

plt.title("House Dataset Correlation Heatmap")

plt.tight_layout()

plt.savefig("./Task04/correlation_heatmap.png")

plt.show()

plt.figure(figsize=(8, 6))

plt.scatter(y_test, y_pred, alpha=0.7)

minimum = min(y_test.min(), y_pred.min())
maximum = max(y_test.max(), y_pred.max())

plt.plot([minimum, maximum],[minimum, maximum],linestyle="--")

plt.xlabel("Actual House Prices")
plt.ylabel("Predicted House Prices")

plt.title("Actual vs Predicted House Prices")

plt.tight_layout()

plt.savefig("./Task04/model_evaluation.png")

plt.show()

findings = f"""
END-TO-END MACHINE LEARNING REPORT
==================================

1. DATASET SUMMARY

Dataset: House Prices

Total Records: {len(df)}

Total Features: {len(features)}

Target Variable: price

Features:
- sqft
- bedrooms
- age
- bathrooms

The dataset was selected because it contains
numerical features suitable for Linear Regression.


2. MODEL CHOICE

Model: Linear Regression

Linear Regression was selected because the
objective is to predict a continuous numerical
value, which is house price.


3. MODEL EVALUATION

Mean Squared Error: {mse:.2f}

R2 Score: {r2:.4f}


4. THREE OBSERVATIONS

1. Square footage is expected to have a positive
   relationship with house prices.

2. House age is expected to have a negative
   relationship with house prices.

3. The R2 score indicates how much variation in
   house prices is explained by the model.


5. DATA LEAKAGE RISK

A potential data leakage risk occurs when the
scaler is fitted using the entire dataset before
splitting it into training and testing sets.

This allows information from the testing data
to influence the scaling process.

To prevent this, the dataset was split first.
The scaler was fitted only on training data and
then used to transform testing data.


6. WHAT WOULD I DO DIFFERENTLY WITH MORE TIME?

I would collect a larger real-world house price
dataset, explore additional features such as
location and property condition, and compare
multiple regression algorithms.
"""

with open("./Task04/findings.txt", "w") as file:
    file.write(findings)
