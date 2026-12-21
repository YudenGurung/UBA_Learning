
import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

CHART_DIR = "./Task04/charts"
os.makedirs(CHART_DIR, exist_ok=True)

url = "https://openlibrary.org/search.json"
params = {
    "q": "subject:science",
    "limit": 100,
    "fields": "key,title,author_name,first_publish_year,ratings_average,ratings_count,number_of_pages_median,subject"
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
results = response.json()["docs"]

rows = []
for book in results:
    rows.append({
        "title": book.get("title"),
        "author": ", ".join(book.get("author_name", [])[:3]) if book.get("author_name") else None,
        "first_publish_year": book.get("first_publish_year"),
        "ratings_average": book.get("ratings_average"),
        "ratings_count": book.get("ratings_count"),
        "pages": book.get("number_of_pages_median")
    })

df = pd.DataFrame(rows)
df.to_csv("dataset.csv", index=False)

numeric_cols = ["first_publish_year", "ratings_average", "ratings_count", "pages"]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["title"]).drop_duplicates(subset=["title"])

print(df.shape)
df.info()
print(df.dtypes)
print(df.isnull().sum())
print((df.isnull().mean() * 100).round(2))
print(df.describe())
print(df["author"].value_counts().head(10))

numeric_data = df.select_dtypes(include="number")
usable_numeric = [
    col for col in numeric_data.columns
    if numeric_data[col].notna().sum() >= 3 and numeric_data[col].nunique() > 1
]

if "first_publish_year" in usable_numeric:
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x="first_publish_year", bins=15)
    plt.title("Distribution of Book Publication Years")
    plt.xlabel("First publication year")
    plt.ylabel("Number of books")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/publication_year_histogram.png")
    plt.close()

if "ratings_average" in usable_numeric:
    plt.figure(figsize=(7, 4))
    sns.boxplot(x=df["ratings_average"].dropna())
    plt.title("Distribution of Average Book Ratings")
    plt.xlabel("Average rating")
    plt.ylabel("Books")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/ratings_boxplot.png")
    plt.close()

top_authors = df["author"].dropna().value_counts().head(10)
if not top_authors.empty:
    plt.figure(figsize=(9, 5))
    top_authors.sort_values().plot(kind="barh")
    plt.title("Top 10 Authors in the Retrieved Results")
    plt.xlabel("Number of book records")
    plt.ylabel("Author")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/top_authors_bar.png")
    plt.close()

scatter_df = df.dropna(subset=["ratings_count", "ratings_average"])
if len(scatter_df) >= 3:
    plt.figure(figsize=(7, 5))
    sns.scatterplot(data=scatter_df, x="ratings_count", y="ratings_average")
    plt.title("Number of Ratings vs Average Rating")
    plt.xlabel("Number of ratings")
    plt.ylabel("Average rating")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/ratings_scatter.png")
    plt.close()

if len(usable_numeric) >= 2:
    corr = df[usable_numeric].corr()
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Book Dataset Correlation Heatmap")
    plt.xlabel("Numeric variables")
    plt.ylabel("Numeric variables")
    plt.tight_layout()
    plt.savefig(f"{CHART_DIR}/correlation_heatmap.png")
    plt.close()
else:
    corr = pd.DataFrame()
    print("Not enough numeric columns with variation to create a correlation heatmap.")

if "first_publish_year" in df.columns and "ratings_average" in df.columns:
    comparison = df.dropna(subset=["first_publish_year", "ratings_average"]).copy()
    if not comparison.empty:
        comparison["period"] = pd.cut(
            comparison["first_publish_year"],
            bins=[0, 1950, 2000, 2026, 2100],
            labels=["Before 1951", "1951-2000", "2001-2026", "After 2026"]
        )
        print(comparison.groupby("period", observed=False)["ratings_average"].mean().round(2))

report_lines = [
    "WEEK 5 - TASK 04: FULL EDA REPORT",
    "",
    f"Number of book records after cleaning: {len(df)}",
    f"Number of columns: {len(df.columns)}",
    "",
    "OBSERVATIONS (review the generated values and charts before submission):",
    f"1. The retrieved dataset contains {len(df)} book records after removing missing titles and duplicate titles.",
    f"2. The publication-year field has {df['first_publish_year'].isna().sum()} missing values.",
    f"3. The average-rating field has {df['ratings_average'].isna().sum()} missing values.",
    f"4. The ratings-count field has {df['ratings_count'].isna().sum()} missing values.",
    f"5. The pages field has {df['pages'].isna().sum()} missing values.",
    "6. Use the publication-year histogram to describe whether publication dates cluster in particular periods.",
    "7. Use the ratings box plot to identify the median, spread and possible outliers.",
    "8. Use the author bar chart to identify authors appearing most often in the retrieved results.",
    "9. Use the scatter plot to discuss whether books with more ratings tend to have higher or lower average ratings.",
    "10. Use the correlation heatmap to identify the strongest numeric relationship; correlation does not prove causation."
]

with open("report.txt", "w", encoding="utf-8") as report:
    report.write("\n".join(report_lines))

