import mysql.connector

conn=mysql.connector.connect(host="localhost",user="root",password="")
cursor = conn.cursor()
cursor.execute("""USE library""")
cursor.execute("""SELECT AVG(rating) FROM books""")

result = cursor.fetchone()

print(f"Average Book Rating: {result[0]:.2f}")
conn.commit()
conn.close()