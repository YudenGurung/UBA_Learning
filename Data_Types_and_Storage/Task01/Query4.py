import mysql.connector

conn=mysql.connector.connect(host="localhost",user="root",password="")
cursor = conn.cursor()
cursor.execute("""USE library""")
cursor.execute("""SELECT genre, COUNT(*) FROM books GROUP BY genre""")

results = cursor.fetchall()

for genre, count in results:
    print(f"Genre: {genre} | Number of Books: {count}")
conn.commit()
conn.close()