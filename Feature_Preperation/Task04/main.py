import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import (StandardScaler,MinMaxScaler,RobustScaler)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

url = (
    "https://archive.ics.uci.edu/ml/"
    "machine-learning-databases/wine-quality/"
    "winequality-red.csv"
)

df = pd.read_csv(url, sep=";")
print(df.head())
print(df.shape)

X = df.drop("quality", axis=1)

y = (df["quality"] >= 6).astype(int)

print("\nTarget Distribution:")
print(y.value_counts())

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.20,random_state=42,stratify=y)

print("\nTraining Rows:", len(X_train))
print("Testing Rows:", len(X_test))

outlier_rows = X_train.sample(n=5,random_state=42).copy()

for column in X_train.columns:

    q1 = X_train[column].quantile(0.25)
    q3 = X_train[column].quantile(0.75)

    iqr = q3 - q1

    extreme_value = q3 + (10 * iqr)
    outlier_rows[column] = extreme_value

outlier_targets = y_train.loc[
    outlier_rows.index
].copy()

X_train_outlier = pd.concat([
    X_train,
    outlier_rows
], ignore_index=True)

y_train_outlier = pd.concat([
    y_train.reset_index(drop=True),
    outlier_targets.reset_index(drop=True)
], ignore_index=True)


print("\nOriginal Training Shape:")
print(X_train.shape)

print("\nTraining Shape After Adding Outliers:")
print(X_train_outlier.shape)

print("\nNumber of Artificial Outlier Rows:", 5)

scalers = {
    "Raw": None,
    "StandardScaler": StandardScaler,
    "MinMaxScaler": MinMaxScaler,
    "RobustScaler": RobustScaler
}

models = {
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "SVM": SVC(kernel="rbf")
}


results = []


def run_experiment(
    dataset_name,
    X_train_data,
    y_train_data
):

    for model_name, model in models.items():

        for scaler_name, scaler_class in scalers.items():

            print(
                "\nRunning:",
                dataset_name,
                model_name,
                scaler_name
            )

            if scaler_class is None:

                scaler = "passthrough"

            else:

                scaler = scaler_class()

            pipeline = Pipeline([
                ("scaler", scaler),
                ("model", model)
            ])

            pipeline.fit(
                X_train_data,
                y_train_data
            )

            predictions = pipeline.predict(X_test)

            accuracy = accuracy_score(
                y_test,
                predictions
            )

            print("Accuracy:", round(accuracy, 4))

            results.append({
                "Dataset": dataset_name,
                "Model": model_name,
                "Scaler": scaler_name,
                "Accuracy": accuracy
            })

run_experiment("Original",X_train,y_train)

run_experiment("With Outliers",X_train_outlier,y_train_outlier)


results_df = pd.DataFrame(results)

print( results_df.to_string(index=False))

for model_name in models:

    model_results = results_df[(results_df["Model"] == model_name) &(results_df["Dataset"] == "With Outliers")]

    best_result = model_results.loc[model_results["Accuracy"].idxmax()]

    print(model_name,"Best Scaler:",best_result["Scaler"],"Accuracy:",round(best_result["Accuracy"], 4))

labels = []
original_accuracy = []
outlier_accuracy = []

for model_name in models:

    for scaler_name in scalers:

        labels.append(model_name + "\n" + scaler_name)

        original_value = results_df[
            (results_df["Dataset"] == "Original") &
            (results_df["Model"] == model_name) &
            (results_df["Scaler"] == scaler_name)
        ]["Accuracy"].values[0]

        outlier_value = results_df[
            (results_df["Dataset"] == "With Outliers") &
            (results_df["Model"] == model_name) &
            (results_df["Scaler"] == scaler_name)
        ]["Accuracy"].values[0]

        original_accuracy.append(original_value)
        outlier_accuracy.append(outlier_value)


x = np.arange(len(labels))

width = 0.35

plt.figure(figsize=(14, 7))

plt.bar(
    x - width / 2,
    original_accuracy,
    width,
    label="Original Dataset"
)

plt.bar(
    x + width / 2,
    outlier_accuracy,
    width,
    label="With 5 Outliers"
)

plt.xlabel("Model and Scaling Method")

plt.ylabel("Accuracy")

plt.title("Scaler Sensitivity Before and After Adding Outliers")

plt.xticks(
    x,
    labels,
    rotation=0
)

plt.ylim(0, 1)

plt.legend()

plt.tight_layout()

plt.savefig("./Task04/scaler_comparison.png",dpi=300)

plt.show()


results_df.to_csv("./Task04/scaler_results.csv",index=False)

