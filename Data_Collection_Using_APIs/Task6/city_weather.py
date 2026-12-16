
import requests,csv

cities = {
    "Kathmandu": (27.7172, 85.3240),
    "Pokhara": (28.2096, 83.9856),
    "Biratnagar": (26.4525, 87.2718)
}

url = "https://api.open-meteo.com/v1/forecast"

all_weather = []

for city, coordinates in cities.items():

    latitude = coordinates[0]
    longitude = coordinates[1]

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_max,precipitation_sum",
        "forecast_days": 7,
        "timezone": "Asia/Kathmandu"
    }
    try:

        response = requests.get(url, params=params, timeout=20)

        if response.status_code == 200:

            data = response.json()

            dates = data["daily"]["time"]
            temperatures = data["daily"]["temperature_2m_max"]
            rainfall = data["daily"]["precipitation_sum"]

            for i in range(len(dates)):

                all_weather.append({
                    "city": city,
                    "date": dates[i],
                    "max_temp": temperatures[i],
                    "precipitation": rainfall[i]
                })

            print("Successfully fetched weather for", city)

        else:
            print("Failed for", city)
            print("Status Code:", response.status_code)
            print("Error:", response.text)

    except requests.RequestException as error:

        print("Request error for", city, ":", error)

fields = ["city", "date", "max_temp", "precipitation"]

with open("nepal_weather.csv", "w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(all_weather)


city_analysis = {}

for city in cities:

    temperatures = []
    total_rainfall = 0

    for row in all_weather:

        if row["city"] == city:

            if row["max_temp"] is not None:
                temperatures.append(row["max_temp"])

            if row["precipitation"] is not None:
                total_rainfall += row["precipitation"]

    if len(temperatures) > 0:

        average_temp = sum(temperatures) / len(temperatures)

        city_analysis[city] = {
            "average_temp": average_temp,
            "total_rainfall": total_rainfall
        }


if city_analysis:

    hottest_city = max(
        city_analysis,
        key=lambda city: city_analysis[city]["average_temp"]
    )
    rainiest_city = max(
        city_analysis,
        key=lambda city: city_analysis[city]["total_rainfall"]
    )
    for city, details in city_analysis.items():
        print("\nCity:", city)
        print("Average Maximum Temperature:",round(details["average_temp"], 2), "°C")
        print("Total Rainfall:",round(details["total_rainfall"], 2), "mm")

    print("\nHottest City:", hottest_city)
    print("Highest Average Temperature:",round(city_analysis[hottest_city]["average_temp"], 2), "°C")

    print("\nRainiest City:", rainiest_city)
    print("Highest Total Rainfall:",round(city_analysis[rainiest_city]["total_rainfall"], 2), "mm")

else:
    print("No weather data was successfully collected.")
