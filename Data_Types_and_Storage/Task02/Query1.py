import mysql.connector, requests

conn=mysql.connector.connect(host="localhost",user="root",password="")
cursor = conn.cursor()
cursor.execute("""USE app""")
cursor.execute("""SELECT * FROM users ORDER BY name ASC""")

results = cursor.fetchall()
for user in results:
    print(f"""
        ID: {user[0]}
        NAME:{user[1]}
        EMAIL: {user[2]}
        PHONE: {user[3]}
        CITY: {user[4]}
        COMPANY_NAME: {user[5]}
        """)
conn.commit()
conn.close()