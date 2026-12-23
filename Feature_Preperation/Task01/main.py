import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline


df = pd.read_csv("./Task01/capstone_posts.csv")

print(df.head())

print(df.shape)

print(df.isnull().sum())


df["title_char_count"] = df["title"].str.len()
df["body_char_count"] = df["body"].str.len()

df["title_avg_word_length"] = df["title"].apply(lambda x: np.mean([len(word) for word in x.split()]))

df["body_avg_word_length"] = df["body"].apply(lambda x: np.mean([len(word) for word in x.split()]))

df["title_question_count"] = df["title"].str.count(r"\?")
df["body_exclamation_count"] = df["body"].str.count("!")

df["post_length_category"] = pd.cut(
    df["body_word_count"],
    bins=[0, 20, 40, float("inf")],
    labels=["Short", "Medium", "Long"]
    )

print(df.head())

rng = np.random.default_rng(42)

missing_rows = rng.choice(
    df.index,
    size=10,
    replace=False
)

df.loc[missing_rows, "title_avg_word_length"] = np.nan
df.loc[missing_rows, "post_length_category"] = np.nan

print(df.isnull().sum())


df.drop(
    columns=["id", "title", "body"],
    inplace=True
    )

X = df.drop("userId", axis=1)
y = df["userId"]

print(X.columns.tolist())

print(y.name)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)


numeric_columns = X_train.select_dtypes(
    include=["int64", "float64"]
    ).columns.tolist()

categorical_columns = X_train.select_dtypes(
    include=["object", "category"]
    ).columns.tolist()

numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
    ])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore",
                              sparse_output=False))
])

preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_columns),
    ("cat", categorical_pipeline, categorical_columns)
])

X_train_prepared = preprocessor.fit_transform(X_train)

X_test_prepared = preprocessor.transform(X_test)

feature_names = preprocessor.get_feature_names_out()

X_train_prepared = pd.DataFrame(
    X_train_prepared,
    columns=feature_names,
    index=X_train.index
    )

X_test_prepared = pd.DataFrame(
    X_test_prepared,
    columns=feature_names,
    index=X_test.index
    )


X_train_prepared.to_csv("X_train.csv", index=False)
X_test_prepared.to_csv("X_test.csv", index=False)

y_train.to_csv("y_train.csv", index=False)
y_test.to_csv("y_test.csv", index=False)

print("\nFinal Training Features:", X_train_prepared.shape)
print("Final Testing Features:", X_test_prepared.shape)

print("\nFinal Training Target:", y_train.shape)
print("Final Testing Target:", y_test.shape)

