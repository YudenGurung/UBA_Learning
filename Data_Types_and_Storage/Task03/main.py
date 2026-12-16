import requests
import mysql.connector

cities = {
    "Kathmandu": (27.72, 85.32),
    "Pokhara": (28.21, 83.99),
    "Biratnagar": (26.45, 87.27),
}

try:
    conn = mysql.connector.connect(host="localhost", user="root", password="")
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS weather")
    cursor.execute("USE weather")
    cursor.execute("DROP TABLE IF EXISTS forecasts")
    cursor.execute("""CREATE TABLE forecasts (id INT AUTO_INCREMENT PRIMARY KEY, city VARCHAR(50), date DATE,max_temp DECIMAL(4,1), min_temp DECIMAL(4,1), humidity INT)""")

    for city, (lat, lon) in cities.items():
        url = (f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
               "&daily=temperature_2m_max,temperature_2m_min,relative_humidity_2m_mean"
               "&timezone=auto")
        response = requests.get(url, timeout=15)
        day = response.json()["daily"]
        for i in range(7):
            cursor.execute(
                "INSERT INTO forecasts (city, date, max_temp, min_temp, humidity) "
                "VALUES (%s, %s, %s, %s, %s)",
                (city, day["time"][i], day["temperature_2m_max"][i],
                 day["temperature_2m_min"][i], day["relative_humidity_2m_mean"][i]))
    conn.commit()
    conn.close()
except requests.RequestException as e:
    print("API error:", e)
except mysql.connector.Error as e:
    print("Database error:", e)
