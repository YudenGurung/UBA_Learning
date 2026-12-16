import requests
import mysql.connector
conn = mysql.connector.connect(host="localhost", user="root", password="")
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS weather")
cursor.execute("USE weather")    
cursor.execute("""SELECT city, date, max_temp FROM forecasts ORDER BY max_temp DESC LIMIT 1""")
city, date,temp = cursor.fetchone()
print(f"Hottest day: {city} on {date} ({temp} C)")

report = f"\n2. Hottest day: {city} on {date} ({temp} C)\n"
conn.commit()
conn.close()