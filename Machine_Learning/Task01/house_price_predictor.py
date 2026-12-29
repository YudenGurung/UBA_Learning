import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("./datasets/houses.csv")

print(df.head())

print(df.shape)

print(df.dtypes)

print(df.describe())

print(df.isnull().sum())


features = ["sqft", "bedrooms", "age", "bathrooms"]

X = df[features]
y = df["price"]


X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LinearRegression()

model.fit(X_train_scaled, y_train)


for feature, coefficient in zip(features, model.coef_):
    print(feature, ":", coefficient)


y_pred = model.predict(X_test_scaled)


mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Mean Squared Error:", mse)
print("R2 Score:", r2)


plt.figure(figsize=(8, 6))

plt.scatter(y_test, y_pred, alpha=0.7)

plt.xlabel("Actual House Prices")
plt.ylabel("Predicted House Prices")
plt.title("Actual vs Predicted House Prices")

plt.savefig("./Task01/actual_vs_predicted.png")
plt.show()

plt.figure(figsize=(8, 6))

plt.bar(features, model.coef_)

plt.xlabel("Features")
plt.ylabel("Coefficient Value")
plt.title("House Price Feature Coefficients")

plt.savefig("./Task01/feature_coefficients.png")
plt.show()
