import os
import requests
import pandas as pd
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def transform(df):
    df = df[["userId", "id", "title", "body"]].copy()
    df["word_count"] = df["title"].fillna("").str.split().str.len()
    df = df[df["word_count"] >= 4].copy()
    df["title"] = df["title"].fillna("").str.strip().str.title()
    df["body"] = df["body"].fillna("").str.strip()
    return df.reset_index(drop=True)


def save_to_csv(df):
    df.to_csv("clean_posts.csv", index=False)


def save_to_mysql(df):

    conn = mysql.connector.connect(host="localhost", user="root", password="")
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS etl")
    cursor.execute("USE etl")
    cursor.execute("""CREATE TABLE IF NOT EXISTS posts (
            userId INT,
            id INT PRIMARY KEY,
            title TEXT,
            body TEXT,
            word_count INT)
                """)
    cursor.execute("DELETE FROM posts")
    insert_sql = """
        INSERT INTO posts (userId, id, title, body, word_count)
        VALUES (%s, %s, %s, %s, %s)
    """
    rows = [
        (int(row.userId), int(row.id), row.title, row.body, int(row.word_count))
        for row in df.itertuples(index=False)
    ]
    cursor.executemany(insert_sql, rows)
    conn.commit()
    cursor.close()
    conn.close()
url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url, timeout=10)
response.raise_for_status()
result = pd.DataFrame(response.json())
clean_df = transform(result)
save_to_csv(clean_df)

top_users = clean_df.groupby("userId").size().sort_values(ascending=False).head(3)
print("\nTop 3 users by number of retained posts:")
print(top_users)

try:
    save_to_mysql(clean_df)
except mysql.connector.Error as error:
    print(f"MySQL save skipped because the database connection failed: {error}")
    print("Check that MySQL is running and your .env credentials are correct.")

except requests.RequestException as error:
    print(f"API request failed: {error}")
except (ValueError, KeyError) as error:
    print(f"Data processing failed: {error}")
