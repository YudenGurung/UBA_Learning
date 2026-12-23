import pandas as pd
import numpy as np
import zipfile
import urllib.request
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


url = "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"

if not os.path.exists("./Task02/hour.csv"):
    urllib.request.urlretrieve(url, "./Task02/bike_sharing.zip")

    with zipfile.ZipFile("./Task02/bike_sharing.zip", "r") as zip_ref:
        file_name = next(
            name for name in zip_ref.namelist()
            if name.endswith("./Task02/hour.csv")
        )

        zip_ref.extract(file_name, ".")

    os.rename(file_name, "./Task02/hour.csv")

df = pd.read_csv("./Task02/hour.csv")

print(df.head())

print(df.shape)

df["datetime"] = (
    pd.to_datetime(df["dteday"]) +
    pd.to_timedelta(df["hr"], unit="h")
)

df["day_of_week"] = df["datetime"].dt.dayofweek

df["hour"] = df["datetime"].dt.hour

df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)

df["temp_humidity"] = (
    df["temp"] * df["hum"]
)

df["temp_wind_ratio"] = (df["temp"] / (df["windspeed"] + 0.01))

print(df["windspeed"].skew())

df["log_windspeed"] = np.log1p(df["windspeed"])

df["temp_category"] = pd.cut(
    df["temp"],
    bins=[0, 0.33, 0.66, 1.0],
    labels=["Low", "Medium", "High"],
    include_lowest=True
)
print(df.head())

median_count = df["cnt"].median()

y = (df["cnt"] > median_count).astype(int)

print("\nDemand Threshold:", median_count)

print(y.value_counts())

baseline_columns = [
    "season",
    "yr",
    "mnth",
    "hr",
    "holiday",
    "weekday",
    "workingday",
    "weathersit",
    "temp",
    "atemp",
    "hum",
    "windspeed"
]

X_baseline = df[baseline_columns].copy()
baseline_categorical = [
    "season", "yr", "mnth", "hr",
    "holiday", "weekday", "workingday",
    "weathersit"
]
X_baseline = pd.get_dummies(
    X_baseline,
    columns=baseline_categorical,
    dtype=int
)

engineered_columns = [
    "season",
    "yr",
    "mnth",
    "holiday",
    "workingday",
    "weathersit",
    "temp",
    "atemp",
    "hum",
    "windspeed",
    "day_of_week",
    "hour",
    "is_weekend",
    "temp_humidity",
    "temp_wind_ratio",
    "log_windspeed",
    "temp_category"
]

X_engineered = df[engineered_columns].copy()

engineered_categorical = [
    "season", "yr", "mnth",
    "holiday", "workingday", "weathersit",
    "day_of_week", "hour", "is_weekend",
    "temp_category"
]

X_engineered = pd.get_dummies(
    X_engineered,
    columns=engineered_categorical,
    dtype=int
)

Xb_train, Xb_test, y_train, y_test = train_test_split(
    X_baseline,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

Xe_train, Xe_test, _, _ = train_test_split(
    X_engineered,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

baseline_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

baseline_model.fit(Xb_train, y_train)

baseline_predictions = baseline_model.predict(Xb_test)

baseline_accuracy = accuracy_score(
    y_test,
    baseline_predictions
)

print("\nBaseline Model Accuracy:")
print(baseline_accuracy)

engineered_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

engineered_model.fit(Xe_train, y_train)

engineered_predictions = engineered_model.predict(Xe_test)

engineered_accuracy = accuracy_score(
    y_test,
    engineered_predictions
)

print("\nEngineered Model Accuracy:")
print(engineered_accuracy)

accuracy_difference = (
    engineered_accuracy - baseline_accuracy
) * 100

results = pd.DataFrame({
    "Model": [
        "Before Feature Engineering",
        "After Feature Engineering"
    ],
    "Accuracy": [
        baseline_accuracy,
        engineered_accuracy
    ]
})

print(results)

print("\nAccuracy Difference:", round(accuracy_difference, 2), "percentage points")

if accuracy_difference > 0:
    print("Feature engineering improved model accuracy.")

elif accuracy_difference < 0:
    print("Feature engineering reduced model accuracy.")

else:
    print("Feature engineering made no difference.")

results.to_csv("./Task02/model_comparison.csv",index=False)

df.to_csv("./Task02/bike_sharing_engineered.csv",index=False)
