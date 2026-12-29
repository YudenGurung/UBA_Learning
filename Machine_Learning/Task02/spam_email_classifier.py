
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score,classification_report,confusion_matrix,precision_score,recall_score)


df = pd.read_csv("./datasets/emails.csv")

print(df.head())

print(df.shape)

print(df.dtypes)

print(df.isnull().sum())

class_counts = df["is_spam"].value_counts()

print(class_counts)

ham_count = class_counts.get(0, 0)
spam_count = class_counts.get(1, 0)

total_emails = len(df)

print("\nHam Emails:", ham_count)
print("Spam Emails:", spam_count)

print("Ham:", round((ham_count / total_emails) * 100, 2), "%")
print("Spam:", round((spam_count / total_emails) * 100, 2), "%")

features = ["word_count","has_link","caps_ratio","num_exclamations"]

X = df[features]
y = df["is_spam"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression(max_iter=1000)

model.fit(X_train_scaled, y_train)

y_pred = model.predict(X_test_scaled)

accuracy = accuracy_score(y_test, y_pred)

print(accuracy)

print(classification_report(
    y_test,
    y_pred,
    target_names=["Ham", "Spam"],
    zero_division=0
))

cm = confusion_matrix(y_test, y_pred)
print(cm)

plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Ham", "Spam"],
    yticklabels=["Ham", "Spam"]
)

plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.title("Spam Email Classification - Confusion Matrix")
plt.savefig("./Task02/confusion_matrix.png")
plt.show()

y_prob = model.predict_proba(X_test_scaled)[:, 1]

y_pred_03 = (y_prob >= 0.3).astype(int)

accuracy_03 = accuracy_score(y_test, y_pred_03)
precision_03 = precision_score(y_test, y_pred_03, zero_division=0)
recall_03 = recall_score(y_test, y_pred_03, zero_division=0)

print("Accuracy:", accuracy)
print("Precision:", precision_score(y_test, y_pred, zero_division=0))
print("Recall:", recall_score(y_test, y_pred, zero_division=0))

print("Accuracy:", accuracy_03)
print("Precision:", precision_03)
print("Recall:", recall_03)
