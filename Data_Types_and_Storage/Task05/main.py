import csv
import json
import sqlite3
import requests


def fetch_data():
    url = "https://earthquake.usgs.gov/fdsnws/event/1/query"
    response = requests.get(url, params={"format": "geojson", "minmagnitude": 4.5}, timeout=30)
    response.raise_for_status()
    return response.json()["features"]


def store_data(conn, quakes):
    conn.execute("DROP TABLE IF EXISTS quakes")
    conn.execute("""CREATE TABLE quakes (id TEXT PRIMARY KEY, place TEXT, magnitude REAL,depth REAL, time TEXT, all_data TEXT)""")
    for q in quakes:
        conn.execute(
            "INSERT INTO quakes VALUES (?, ?, ?, ?, datetime(?, 'unixepoch'), ?)",
            (q["id"], q["properties"]["place"], q["properties"]["mag"],
             q["geometry"]["coordinates"][2], q["properties"]["time"] / 1000,
             json.dumps(q)))
    conn.commit()


def run_report(conn):
    queries = {
        "Top 5 strongest earthquakes":
            "SELECT place, magnitude, time FROM quakes ORDER BY magnitude DESC LIMIT 5",
        "Earthquakes per day":
            "SELECT date(time), COUNT(*) FROM quakes GROUP BY date(time)",
        "Average magnitude and depth":
            "SELECT ROUND(AVG(magnitude), 2), ROUND(AVG(depth), 2) FROM quakes",
    }
    with open(".\\Task05\\report.csv", "w", newline="") as csv_file:
        with open(".\\Task05\\report.txt", "w") as txt_file:
            writer = csv.writer(csv_file)
            for title, sql in queries.items():
                rows = conn.execute(sql).fetchall()
                print("\n" + title)
                txt_file.write("\n" + title + "\n")
                writer.writerow([title])
                for row in rows:
                    print(row)
                    txt_file.write(str(row) + "\n")
                    writer.writerow(row)


try:
    quakes = fetch_data()
    conn = sqlite3.connect(".\\Task05\\quakes.db")
    store_data(conn, quakes)
    run_report(conn)
    conn.close()
except requests.RequestException as e:
    print("API error:", e)
except sqlite3.Error as e:
    print("Database error:", e)
except OSError as e:
    print("File error:", e)