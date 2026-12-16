import mysql.connector

conn=mysql.connector.connect(host="localhost",user="root",password="")
cursor = conn.cursor()
cursor.execute("""USE library""")
cursor.execute("""SELECT * FROM books WHERE genre = 'Fiction' AND rating > 4.0""")

results = cursor.fetchall()

for book in results:
    print(f"""
        ID: {book[0]}
        Title: {book[1]}
        Author: {book[2]}
        Year: {book[3]}
        Rating: {book[5]}
        """)
conn.commit()
conn.close()