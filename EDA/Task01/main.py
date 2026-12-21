"""
1. The dataset contains the number of rows and columns printed.
2. The missing-value summary shows which columns need attention.
3. Compare the mean and median of numeric columns to identify possible skew.
4. Histograms show the shape of each numeric column's distribution.
5. Box plots help identify possible outliers; investigate them before deciding
   whether to keep or remove them.
"""


import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

CHART_DIR = "charts"
os.makedirs(CHART_DIR, exist_ok=True)

df = pd.read_csv("capstone_posts.csv")

print(df.shape)
df.info()
print(df.dtypes)

print(df.isnull().sum())

print((df.isnull().mean() * 100).round(2))


print(df.describe(include="all"))

numeric_cols = df.select_dtypes(include="number").columns.tolist()
categorical_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()

if numeric_cols:
    for col in numeric_cols[:3]:
        mean_value = df[col].mean()
        median_value = df[col].median()
        print(f"{col}: mean={mean_value:.2f}, median={median_value:.2f}. "
              "A noticeable gap may indicate skewness or outliers.")
else:
    print("No numeric columns were found.")

if categorical_cols:
    category_col = categorical_cols[0]
    print(df[category_col].value_counts(dropna=False))
else:
    print("\nNo categorical columns were found for value_counts().")

for col in numeric_cols:
    plt.figure(figsize=(7, 5))
    df[col].dropna().hist(bins=10, edgecolor="black")
    plt.title(f"Distribution of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/hist_{col}.png")
    plt.close()

for col in numeric_cols[:2]:
    plt.figure(figsize=(7, 4))
    sns.boxplot(x=df[col])
    plt.title(f"Box Plot of {col}")
    plt.xlabel(col)
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/box_{col}.png")
    plt.close()

if len(numeric_cols) >= 2:
    pair_df = df[numeric_cols].dropna()
    if not pair_df.empty:
        sns.pairplot(pair_df)
        plt.savefig(f"{CHART_DIR}/pairplot.png")
        plt.close()


