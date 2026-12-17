import mysql.connector
import requests
import pandas as pd
def transform(df):
    if df.empty:
        return df

    df = df[["userId", "id", "title", "body"]].copy()

    # Handle missing values and duplicate records.
    df = df.drop_duplicates(subset=["id"])
    df["title"] = df["title"].fillna("").astype(str).str.strip()
    df["body"] = df["body"].fillna("").astype(str).str.strip()

    # Make sure identifiers are numeric.
    df["userId"] = pd.to_numeric(df["userId"], errors="coerce")
    df["id"] = pd.to_numeric(df["id"], errors="coerce")
    df = df.dropna(subset=["userId", "id"])
    df["userId"] = df["userId"].astype(int)
    df["id"] = df["id"].astype(int)

    # Add two calculated columns.
    df["title_word_count"] = df["title"].str.split().str.len()
    df["body_word_count"] = df["body"].str.split().str.len()

    return df.reset_index(drop=True)


def load(df):
    if df.empty:
        print("No transformed data to save.")
        return
    df.to_csv("capstone_posts.csv", index=False)
    conn = mysql.connector.connect(host="localhost", user="root", password="")
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS posts")
    cursor.execute("USE posts")
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS capstone_posts (
            userId INT,
            id INT PRIMARY KEY,
            title TEXT,
            body TEXT,
            title_word_count INT,
            body_word_count INT)
            """)
    cursor.execute("DELETE FROM capstone_posts")

    query = """
        INSERT INTO capstone_posts
        (userId, id, title, body, title_word_count, body_word_count)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    records = [
        tuple(row)
        for row in df[
            ["userId", "id", "title", "body",
             "title_word_count", "body_word_count"]
        ].itertuples(index=False, name=None)
    ]

    cursor.executemany(query, records)

    conn.commit()

    cursor.close()
    conn.close()


try:
    API_URL = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(API_URL, timeout=10).json()
    raw_df = pd.DataFrame(response)
    if raw_df.empty:
        print("ETL stopped because extraction returned no data.")
    clean_df = transform(raw_df)
    load(clean_df)
except requests.RequestException as error:
    print(f"Could not retrieve API data: {error}")
except mysql.connector.Error as error:
    print(f"MySQL error: {error}")
except (KeyError, ValueError) as error:
        print(f"ETL processing/loading failed: {error}")
