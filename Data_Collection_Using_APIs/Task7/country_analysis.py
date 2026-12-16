
import requests
import csv
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")


params = {
        "region": "Asia",
        "limit": 100,
        "response_fields": "names.common,capitals,population,area.kilometers"
    }

try:

    response = requests.get('https://api.restcountries.com/countries/v5', headers={'Authorization': f'Bearer {api_key}'},params=params)

    if response.status_code == 200:

        data = response.json()
        countries = data["data"]["objects"]

        country_data = []

        for country in countries:

            name = country["names"]["common"]

            capital_list = country.get("capitals", [])

            if capital_list:
                capital = capital_list[0]["name"]
            else:
                capital = "N/A"

            population = country.get("population", 0)
            area = country.get("area", {}).get("kilometers", 0)

            if area and area > 0:
                density = population / area
            else:
                density = 0

            country_data.append({
                "name": name,
                "capital": capital,
                "population": population,
                "area": area,
                "density": density
            })
        fields = [
            "name",
            "capital",
            "population",
            "area",
            "density"
        ]

        with open("asia_countries.csv", "w", newline="") as f:

            writer = csv.DictWriter(f, fieldnames=fields)

            writer.writeheader()
            writer.writerows(country_data)

        print("Country data saved to asia_countries.csv")

        populated_countries = sorted(
            country_data,
            key=lambda x: x["population"],
            reverse=True
        )
        dense_countries = sorted(
            country_data,
            key=lambda x: x["density"],
            reverse=True
        )

        for country in populated_countries[:5]:

            print("\nCountry:", country["name"])
            print("Population:", country["population"])


        for country in dense_countries[:5]:

            print("\nCountry:", country["name"])
            print("Population Density:",
                  round(country["density"], 2), "people/km2")

        with open("asia_report.txt", "w", newline="") as file:

            file.write("ASIA COUNTRY ANALYSIS REPORT\n")
            file.write("TOP 5 MOST POPULATED COUNTRIES\n")
            for country in populated_countries[:5]:
                file.write(
                    f"{country['name']} - "
                    f"Population: {country['population']}\n"
                )

            file.write("\nTOP 5 HIGHEST POPULATION DENSITY\n")
            for country in dense_countries[:5]:

                file.write(
                    f"{country['name']} - "
                    f"Density: {round(country['density'], 2)} "
                    f"people/km2\n"
                )

    else:

        print("Failed to fetch country data.")
        print("Status Code:", response.status_code)
        print("Error:", response.text)

except requests.RequestException as error:

    print("API request failed:", error)
