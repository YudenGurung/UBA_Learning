import pandas as pd


df = pd.read_csv("messy_students.csv")


for column in ["name", "gender"]:
    df[column] = df[column].astype("string").str.strip()

df["name"] = df["name"].str.title()
df["gender"] = df["gender"].str.title()


df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["score"] = pd.to_numeric(df["score"], errors="coerce")

df.loc[df["score"] < 0, "score"] = pd.NA
df.loc[df["score"] > 100, "score"] = pd.NA

df.loc[df["age"] < 5, "age"] = pd.NA
df.loc[df["age"] > 100, "age"] = pd.NA


df = df.dropna(subset=["name"])
df["age"] = df["age"].fillna(df["age"].median())
df["score"] = df["score"].fillna(df["score"].median())

df = df.drop_duplicates()


df["age"] = df["age"].round().astype(int)
df["score"] = df["score"].round(2)

def assign_grade(score):
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "F"

df["grade"] = df["score"].apply(assign_grade)

df.to_csv("clean_students.csv", index=False)

