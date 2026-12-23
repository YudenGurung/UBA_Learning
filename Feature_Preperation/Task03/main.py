
import pandas as pd
import numpy as np
import time

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import (
    StandardScaler,
    LabelEncoder,
    OneHotEncoder,
    OrdinalEncoder
)
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


columns = [
    "age",
    "workclass",
    "fnlwgt",
    "education",
    "education-num",
    "marital-status",
    "occupation",
    "relationship",
    "race",
    "sex",
    "capital-gain",
    "capital-loss",
    "hours-per-week",
    "native-country",
    "income"
]

url = ("https://archive.ics.uci.edu/""ml/machine-learning-databases/adult/adult.data")

df = pd.read_csv(
    url,
    names=columns,
    skipinitialspace=True,
    na_values="?"
    )

print(df.head())

print(df.shape)



df.drop(columns=["fnlwgt", "education-num"],inplace=True)


df.dropna(subset=["income"], inplace=True)


X = df.drop("income", axis=1)
y = df["income"].str.strip()

numeric_columns = X.select_dtypes(include=["int64", "float64"]).columns.tolist()

categorical_columns = X.select_dtypes(include=["object"]).columns.tolist()

print(numeric_columns)

print(categorical_columns)

cardinality = X[categorical_columns].nunique()

print(cardinality)

for column in categorical_columns:

    count = cardinality[column]

    if count <= 7:
        category = "Low"

    elif count <= 15:
        category = "Medium"

    else:
        category = "High"

    print(column, ":", count, "-", category)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining Rows:", len(X_train))
print("Testing Rows:", len(X_test))



numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])


X_train_label = X_train.copy()
X_test_label = X_test.copy()

label_imputer = SimpleImputer(strategy="most_frequent")

X_train_label[categorical_columns] = label_imputer.fit_transform(
    X_train_label[categorical_columns]
    )

X_test_label[categorical_columns] = label_imputer.transform(
    X_test_label[categorical_columns]
    )

label_encoders = {}

for column in categorical_columns:

    le = LabelEncoder()

    X_train_label[column] = le.fit_transform(
        X_train_label[column]
    )

    mapping = {
        category: index
        for index, category in enumerate(le.classes_)
    }

    X_test_label[column] = (
        X_test_label[column]
        .map(mapping)
        .fillna(-1)
        .astype(int)
    )

    label_encoders[column] = le


label_num_imputer = SimpleImputer(strategy="median")

X_train_label[numeric_columns] = label_num_imputer.fit_transform(
    X_train_label[numeric_columns]
)

X_test_label[numeric_columns] = label_num_imputer.transform(
    X_test_label[numeric_columns]
)

label_scaler = StandardScaler()

X_train_label[numeric_columns] = label_scaler.fit_transform(
    X_train_label[numeric_columns]
)

X_test_label[numeric_columns] = label_scaler.transform(
    X_test_label[numeric_columns]
)

onehot_categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(
        handle_unknown="ignore",
        sparse_output=False
    ))
])

onehot_preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_columns),
    ("cat", onehot_categorical_pipeline, categorical_columns)
])

X_train_onehot = onehot_preprocessor.fit_transform(X_train)

X_test_onehot = onehot_preprocessor.transform(X_test)

education_order = [
    "Preschool",
    "1st-4th",
    "5th-6th",
    "7th-8th",
    "9th",
    "10th",
    "11th",
    "12th",
    "HS-grad",
    "Some-college",
    "Assoc-voc",
    "Assoc-acdm",
    "Bachelors",
    "Masters",
    "Prof-school",
    "Doctorate"
]

nominal_columns = [
    column for column in categorical_columns
    if column != "education"
]

education_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OrdinalEncoder(
        categories=[education_order],
        handle_unknown="use_encoded_value",
        unknown_value=-1
    ))
])

nominal_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(
        handle_unknown="ignore",
        sparse_output=False
    ))
])

ordinal_preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_columns),
    ("education", education_pipeline, ["education"]),
    ("nominal", nominal_pipeline, nominal_columns)
])

X_train_ordinal = ordinal_preprocessor.fit_transform(X_train)

X_test_ordinal = ordinal_preprocessor.transform(X_test)

results = []

def evaluate_model(name, X_train_encoded, X_test_encoded):

    model = LogisticRegression(max_iter=2000)

    start_time = time.perf_counter()

    model.fit(X_train_encoded, y_train)

    end_time = time.perf_counter()

    training_time = end_time - start_time

    predictions = model.predict(X_test_encoded)

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    feature_count = X_train_encoded.shape[1]

    results.append({
        "Encoding": name,
        "Accuracy": round(accuracy, 4),
        "Training Time (seconds)": round(training_time, 4),
        "Feature Count": feature_count
    })

    print("\n", name)

    print("Accuracy:", round(accuracy, 4))
    print("Training Time:", round(training_time, 4))
    print("Feature Count:", feature_count)

evaluate_model(
    "Label Encoding",
    X_train_label,
    X_test_label
)


evaluate_model(
    "One-Hot Encoding",
    X_train_onehot,
    X_test_onehot
)


evaluate_model(
    "Ordinal Encoding",
    X_train_ordinal,
    X_test_ordinal
)


results_df = pd.DataFrame(results)

print("\nFINAL ENCODING COMPARISON:")

print(results_df.to_string(index=False))


import os

os.makedirs("./Task03/output", exist_ok=True)

results_df.to_csv("./Task03/output/encoding_comparison.csv",index=False)

