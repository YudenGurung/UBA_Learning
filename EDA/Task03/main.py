"""
print(f"Correlation between study hours and score: {study_score_corr:.2f}")
print("More study time is associated with higher scores in this generated dataset,")
print("but it does not guarantee a higher score for every individual student.")
print("Other factors and the random noise also affect the generated scores.")

print(f"\nDataset saved as students.csv; charts saved in '{CHART_DIR}'.")
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
CHART_DIR = "./Task03/charts"
os.makedirs(CHART_DIR, exist_ok=True)

number_of_students = 50
study_hours = np.random.uniform(0.5, 6.0, number_of_students)
sleep_hours = np.random.normal(7.2, 1.0, number_of_students).clip(4.0, 10.0)
attendance_pct = np.random.uniform(55, 100, number_of_students)

noise = np.random.normal(0, 8, number_of_students)
score = (35+ study_hours * 6+ (attendance_pct - 75) * 0.25+ (sleep_hours - 7) * 1.5+ noise).clip(0, 100)

passed = np.where(score >= 50, "Yes", "No")

df = pd.DataFrame({
    "name": [f"Student_{i + 1}" for i in range(number_of_students)],
    "study_hours": study_hours.round(2),
    "sleep_hours": sleep_hours.round(2),
    "attendance_pct": attendance_pct.round(2),
    "score": score.round(2),
    "passed": passed
})

df.to_csv("./Task03/students.csv", index=False)


print(df.shape)
df.info()
print(df.dtypes)
print(df.isnull().sum())
print((df.isnull().mean() * 100).round(2))
print(df.describe())
print(df["passed"].value_counts())

numeric_df = df.select_dtypes(include="number")

for col in numeric_df.columns:
    plt.figure(figsize=(7, 5))
    sns.histplot(data=df, x=col, bins=10)
    plt.title(f"Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/hist_{col}.png")
    plt.close()

for col in ["study_hours", "score"]:
    plt.figure(figsize=(7, 4))
    sns.boxplot(x=df[col])
    plt.title(f"Box Plot of {col}")
    plt.xlabel(col)
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/box_{col}.png")
    plt.close()

corr = numeric_df.corr()
print(corr)

plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("Student Dataset Correlation Heatmap")
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/correlation_heatmap.png")
plt.close()

pairs = corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool)).stack()
sorted_pairs = pairs.reindex(pairs.abs().sort_values(ascending=False).index)

print(sorted_pairs.head(3))
print(sorted_pairs.tail(3))

top_pairs = sorted_pairs.head(2)
for (x_col, y_col), value in top_pairs.items():
    plt.figure(figsize=(7, 5))
    sns.regplot(data=df, x=x_col, y=y_col)
    plt.title(f"{x_col} vs {y_col} (r = {value:.2f})")
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/scatter_{x_col}_{y_col}.png")
    plt.close()

sns.pairplot(df, vars=numeric_df.columns, hue="passed")
plt.savefig(f"{CHART_DIR}/pairplot_by_passed.png")
plt.close()

study_score_corr = corr.loc["study_hours", "score"]

