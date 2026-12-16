import requests
import mysql.connector
conn = mysql.connector.connect(host="localhost", user="root", password="")
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS weather")
cursor.execute("USE weather")    
cursor.execute("""SELECT city, ROUND(AVG(max_temp), 2) AS average
                   FROM forecasts GROUP BY city ORDER BY average DESC LIMIT 1""")
city, average = cursor.fetchone()
print(f"\n Highest average max temperature: {city} ({average} C)\n")

report = "WEATHER SUMMARY\n"
report += f"\n1. Highest average max temperature: {city} ({average} C)\n"
conn.commit()
conn.close()