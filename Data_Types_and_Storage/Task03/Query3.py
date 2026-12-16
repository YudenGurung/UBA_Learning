import requests
import mysql.connector
conn = mysql.connector.connect(host="localhost", user="root", password="")
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS weather")
cursor.execute("USE weather")    
cursor.execute("""SELECT city, date, max_temp - min_temp FROM forecasts WHERE max_temp - min_temp > 10""")
city, date,temp = cursor.fetchone()
report = "\n3. Days with difference greater than 10 C:\n"
for city, date, diff in cursor.fetchall():
        report += f"   {city} {date}: {diff} C\n"
        print(f"{city} {date}: {diff} C\n")
conn.commit()
conn.close()
