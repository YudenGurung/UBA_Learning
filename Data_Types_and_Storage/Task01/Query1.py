import mysql.connector

conn=mysql.connector.connect(host="localhost",user="root",password="")
cursor = conn.cursor()
cursor.execute("""USE library""")
cursor.execute("""SELECT * FROM books WHERE year > 2000 ORDER BY rating DESC""")

results = cursor.fetchall()

for book in results:
    print(f"""
        ID: {book[0]}
        Title: {book[1]}
        Author: {book[2]}
        Year: {book[3]}
        Genre: {book[4]}
        Rating: {book[5]}
        """)
conn.commit()
conn.close()