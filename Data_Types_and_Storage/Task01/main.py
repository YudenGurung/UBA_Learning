import mysql.connector

conn=mysql.connector.connect(host="localhost",user="root",password="")
cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS library")
cursor.execute("USE library")
cursor.execute("DROP TABLE IF EXISTS library")
cursor.execute("""CREATE TABLE IF NOT EXISTS books(id INT PRIMARY KEY, title TEXT, author TEXT, year INT, genre TEXT, rating REAL)""")
books = [
    (1,"The Hobbit", "J.R.R. Tolkien", 1937, "Fantasy", 4.8),
    (2,"1984", "George Orwell", 1949, "Dystopian", 4.7),
    (3,"The Book Thief", "Markus Zusak", 2005, "Historical Fiction", 4.6),
    (4,"The Silent Patient", "Alex Michaelides", 2019, "Mystery", 4.3),
    (5,"Pride and Prejudice", "Jane Austen", 1813, "Romance", 4.5),
    (6,"The Da Vinci Code", "Dan Brown", 2003, "Thriller", 4.2),
    (7,"A Brief History of Time", "Stephen Hawking", 1988, "Science", 4.4),
    (8,"To Kill a Mockingbird", "Harper Lee", 1960, "Fiction", 4.6)
]

cursor.executemany("""INSERT INTO  books(id,title, author, year,genre,rating) 
                    VALUES (%s,%s,%s,%s,%s,%s)""",books)
conn.commit()
conn.close()
#Query2

