import requests, mysql.connector
users = requests.get("https://jsonplaceholder.typicode.com/users", timeout=5).json()

posts = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=5).json()

try:
    conn=mysql.connector.connect(host="localhost",user="root",password="")
    cursor = conn.cursor()
    cursor.execute("""CREATE DATABASE IF NOT EXISTS app""")
    cursor.execute("""USE app""")
    cursor.execute("DROP TABLE IF EXISTS app")
    cursor.execute("""CREATE TABLE IF NOT EXISTS users (id INT PRIMARY KEY,name TEXT,email TEXT,phone TEXT UNIQUE,city TEXT,company_name TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS posts(id INT PRIMARY KEY, user_id INT,title TEXT,body TEXT,FOREIGN KEY (user_id) REFERENCES users(id))""")
    useR=[]
    for user in users:
            user_id = user["id"]
            name = user["name"]
            email = user["email"]
            phone = user["phone"]
            city = user["address"]["city"]
            company_name = user["company"]["name"]

            useR.append((
                user_id,
                name,
                email,
                phone,
                city,
                company_name
            ))

    cursor.executemany("""INSERT INTO users(id, name, email, phone, city, company_name)VALUES (%s, %s, %s, %s, %s, %s)""", useR)
    conn.commit()

    posT = []
    for post in posts:
        if post["userId"] in [1, 2, 3]:

            posT.append((
                post["id"],
                post["userId"],
                post["title"],
                post["body"]
            ))

    cursor.executemany("""INSERT INTO posts (id, user_id, title, body) VALUES (%s, %s, %s, %s)""", posT)

    conn.commit()
    conn.close()
except mysql.connector.Error as e:
    if conn:
        conn.rollback()

    print("MySQL Error:", e)

except (KeyError, TypeError) as e:
    if conn:
        conn.rollback()

    print("Data processing error:", e)
finally:
    if cursor:
        cursor.close()

    if conn and conn.is_connected():
        conn.close()