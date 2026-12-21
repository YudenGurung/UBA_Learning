"""
1. The dataset contains daily maximum and minimum temperatures for five cities.
2. Compare the city means to identify which city was warmest on average.
3. Compare the standard deviations to identify which city had the widest spread.
4. The box plot shows differences in medians, spread and possible outliers.
5. The IQR output identifies values outside the overall maximum-temperature range.
Use the printed summary and charts to replace these prompts with exact city names and values.
"""

import mysql.connector
import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

CITIES = {
    "Kathmandu": (27.7172, 85.3240),
    "London": (51.5072, -0.1276),
    "Tokyo": (35.6762, 139.6503),
    "Sydney": (-33.8688, 151.2093),
    "New York": (40.7128, -74.0060)
}

CHART_DIR = "charts"
os.makedirs(CHART_DIR, exist_ok=True)

all_rows = []

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
)

cursor = conn.cursor()

cursor.execute("CREATE DATABASE IF NOT EXISTS weather")
cursor.execute("USE weather")

cursor.execute("DROP TABLE IF EXISTS forecasts")

cursor.execute("""CREATE TABLE forecasts (
        id INT AUTO_INCREMENT PRIMARY KEY,
        city VARCHAR(50),
        date DATE,
        max_temp DECIMAL(4,1),
        min_temp DECIMAL(4,1),
        humidity INT
        )
    """)

for city, (lat, lon) in CITIES.items():
    url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        "&daily=temperature_2m_max,temperature_2m_min,relative_humidity_2m_mean"
        "&forecast_days=7"
        "&timezone=auto"
    )

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    day = response.json()["daily"]

    for i in range(7):

        cursor.execute(
            "INSERT INTO forecasts (city, date, max_temp, min_temp, humidity) "
            "VALUES (%s, %s, %s, %s, %s)",

            (
                city,
                day["time"][i],
                day["temperature_2m_max"][i],
                day["temperature_2m_min"][i],
                day["relative_humidity_2m_mean"][i]
            )
        )

    conn.commit()

conn.close()

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="weather"
)

df = pd.read_sql_query("SELECT * FROM forecasts", conn)

conn.close()

print(df.shape)
df.info()
print(df.dtypes)
print(df.isnull().sum())
print(df.describe())
print(df["city"].value_counts())


plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="max_temp", bins=12, kde=False)
plt.title("Distribution of Maximum Temperatures Across Five Cities")
plt.xlabel("Maximum temperature (°C)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/all_cities_histogram.png")
plt.close()

plt.figure(figsize=(9, 5))
sns.boxplot(data=df, x="city", y="max_temp")
plt.title("Maximum Temperature by City")
plt.xlabel("City")
plt.ylabel("Maximum temperature (°C)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/max_temp_by_city_boxplot.png")
plt.close()



for city in df["city"].unique():

    city_data = df[df["city"] == city]

    q1 = city_data["max_temp"].quantile(0.25)
    q3 = city_data["max_temp"].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outliers = city_data[
        (city_data["max_temp"] < lower_bound) |
        (city_data["max_temp"] > upper_bound)
    ]

    print("\nCity:", city)
    print("Lower bound:", lower_bound)
    print("Upper bound:", upper_bound)
    print("Outliers:")
    print(outliers[["date", "max_temp"]])


plt.figure(figsize=(9, 5))
for city in df["city"].unique():
    city_data = df.loc[df["city"] == city, "max_temp"].dropna()
    if len(city_data) > 1 and city_data.nunique() > 1:
        sns.kdeplot(city_data, label=city, fill=False)
plt.title("Maximum Temperature Distribution by City (KDE)")
plt.xlabel("Maximum temperature (°C)")
plt.ylabel("Density")
plt.legend()
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/city_temperature_kde.png")
plt.close()

summary = df.groupby("city")["max_temp"].agg(
    mean="mean",
    median="median",
    std="std",
    min="min",
    max="max"
).round(2)

print(summary)
summary.to_csv("city_temperature_summary.csv")




