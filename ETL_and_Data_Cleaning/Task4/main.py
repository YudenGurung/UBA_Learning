import pandas as pd

def assign_grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"


def categorize_score(score):
    if score >= 80:
        return "High"
    elif score >= 50:
        return "Medium"
    else:
        return "Low"



df = pd.read_csv("clean_students.csv")

df["score"] = pd.to_numeric(df["score"], errors="coerce")
df = df.dropna(subset=["score"]).copy()
    
df["grade"] = df["score"].apply(assign_grade)
df["passed"] = df["score"] >= 50
df["score_category"] = df["score"].apply(categorize_score)
df["rank"] = df["score"].rank(ascending=False, method="min").astype(int)

grade_summary = df.groupby("grade")["score"].agg(
        count="count",
        mean="mean",
        minimum="min",
        maximum="max"
    )
print("Statistics by grade:")
print(grade_summary)

df = df.sort_values("rank").reset_index(drop=True)
print("\nTop 5 students:")
print(df.head(5).to_string(index=False))

df.to_csv("enriched_students.csv", index=False)