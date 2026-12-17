import os
import requests
import pandas as pd
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def transform(users, posts):
    df_users = pd.json_normalize(users)
    df_users = df_users[["id", "name", "email", "address.city"]]
    df_users = df_users.rename(columns={"address.city": "city"})

    df_posts = pd.DataFrame(posts)[["userId", "title"]]
    df_posts = df_posts.rename(columns={"userId": "id"})

    merged_data = pd.merge(df_users, df_posts, on="id", how="left")

    post_counts = df_posts.groupby("id").size().reset_index(name="post_count")
    merged_data = pd.merge(merged_data, post_counts, on="id", how="left")
    merged_data["post_count"] = merged_data["post_count"].fillna(0).astype(int)

    return merged_data


def load_data(df):
    df.to_csv("merged_data.csv", index=False)
    print("Saved merged_data.csv")

    conn = mysql.connector.connect(host="localhost", user="root", password="")
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS weather")
    cursor.execute("USE weather")   
    cursor.execute("""CREATE TABLE IF NOT EXISTS merged_users_posts (
            id INT,
            name VARCHAR(255),
            email VARCHAR(255),
            city VARCHAR(255),
            title TEXT,
            post_count INT)
            """)
    cursor.execute("DELETE FROM merged_users_posts")
    insert_sql = """
        INSERT INTO merged_users_posts
        (id, name, email, city, title, post_count)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    rows = [
        (
            int(row.id), row.name, row.email, row.city,
            row.title, int(row.post_count)
        )
        for row in df.itertuples(index=False)
    ]
    cursor.executemany(insert_sql, rows)
    conn.commit()
    cursor.close()
    conn.close()

try:
    users_response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10).json()
    posts_response = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=10).json()
    users, posts = users_response,posts_response
    merged_data = transform(users, posts)
    print(merged_data.head())
    load_data(merged_data)
except requests.RequestException as error:
    print(f"API request failed: {error}")
except mysql.connector.Error as error:
    print(f"MySQL error: {error}")
except (KeyError, ValueError) as error:
    print(f"Data processing error: {error}")
