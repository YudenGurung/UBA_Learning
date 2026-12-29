import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (mean_squared_error,r2_score, accuracy_score,confusion_matrix)

houses = pd.read_csv("./datasets/houses.csv")
emails = pd.read_csv("./datasets/emails.csv")

print("House Dataset:")
print(houses.head())

print("\nEmail Dataset:")
print(emails.head())


def train_evaluate(X, y, model_type):

    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y if model_type == "logistic" else None)

    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    if model_type == "linear":

        model = LinearRegression()

    elif model_type == "logistic":

        model = LogisticRegression(max_iter=1000)

    else:

        raise ValueError("Invalid model type")

    model.fit(X_train_scaled, y_train)

    y_pred = model.predict(X_test_scaled)

    if model_type == "linear":

        score = r2_score(y_test, y_pred)
        metric = "R2 Score"

    else:

        score = accuracy_score(y_test, y_pred)
        metric = "Accuracy"

    return model, y_test, y_pred, score, metric

house_features = [
    "sqft",
    "bedrooms",
    "age",
    "bathrooms"
]

X_house = houses[house_features]
y_house = houses["price"]

email_features = [
    "word_count",
    "has_link",
    "caps_ratio",
    "num_exclamations"
]

X_email = emails[email_features]
y_email = emails["is_spam"]


house_model, house_actual, house_predicted, house_score, house_metric = (
    train_evaluate(X_house, y_house, "linear")
)

email_model, email_actual, email_predicted, email_score, email_metric = (
    train_evaluate(X_email, y_email, "logistic")
)

comparison = pd.DataFrame({

    "Model": [
        "Linear Regression",
        "Logistic Regression"
    ],

    "Dataset": [
        "House Prices",
        "Spam Emails"
    ],

    "Key Metric": [
        house_metric,
        email_metric
    ],

    "Score": [
        house_score,
        email_score
    ]

})

print("\nModel Comparison:")
print(comparison)

comparison.to_csv("./Task03/comparison_results.csv", index=False)

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

axes[0].scatter(
    house_actual,
    house_predicted,
    alpha=0.7
)

axes[0].set_xlabel("Actual House Prices")
axes[0].set_ylabel("Predicted House Prices")
axes[0].set_title("Linear Regression - House Prices")


cm = confusion_matrix(email_actual, email_predicted)

sns.heatmap(cm,annot=True,fmt="d",cmap="Blues",xticklabels=["Ham", "Spam"],yticklabels=["Ham", "Spam"],ax=axes[1])

axes[1].set_xlabel("Predicted Label")
axes[1].set_ylabel("Actual Label")
axes[1].set_title("Logistic Regression - Spam Classification")


plt.tight_layout()

plt.savefig("./Task02/model_comparison.png")

plt.show()

bonus_model, bonus_actual, bonus_predicted, bonus_score, bonus_metric = (
    train_evaluate(X_email, y_email, "linear")
)

print("R2 Score:", bonus_score)
