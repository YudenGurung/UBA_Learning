
import requests
import csv

# Kathmandu coordinates
latitude = 27.7172
longitude = 85.3240

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": latitude,
    "longitude": longitude,
    "daily": "temperature_2m_max",
    "forecast_days": 7,
    "timezone": "Asia/Kathmandu"
}

response = requests.get(url,params=params)

if response.status_code == 200:

    data = response.json()

    dates = data["daily"]["time"]
    temperatures = data["daily"]["temperature_2m_max"]

    weather_data = []

    for i in range(len(dates)):
        weather_data.append({
            "date": dates[i],
            "max_temp": temperatures[i]
        })

    fields = ["date", "max_temp"]

    with open("weather.csv", "w", newline="") as f:

        writer = csv.DictWriter(f, fieldnames=fields)

        writer.writeheader()
        writer.writerows(weather_data)

    hottest_day = max(weather_data, key=lambda x: x["max_temp"])
    coldest_day = min(weather_data, key=lambda x: x["max_temp"])

    print("Hottest Day:")
    print("Date:", hottest_day["date"])
    print("Maximum Temperature:", hottest_day["max_temp"], "°C")

    print("\nColdest Day:")
    print("Date:", coldest_day["date"])
    print("Maximum Temperature:", coldest_day["max_temp"], "°C")

    with open("weather_summary.txt", "w") as file:

        file.write("Kathmandu Weather Summary\n")

        file.write(
            f"Hottest Day: {hottest_day['date']} "
            f"({hottest_day['max_temp']} °C)\n"
        )

        file.write(
            f"Coldest Day: {coldest_day['date']} "
            f"({coldest_day['max_temp']} °C)\n"
        )

    print("\nWeather summary saved to weather_summary.txt")


