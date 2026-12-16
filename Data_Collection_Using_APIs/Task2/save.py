import requests,csv
url="https://jsonplaceholder.typicode.com/posts"
response =requests.get(url)

if response.status_code==200:
    posts = response.json()

    fields = ["id", "title", "body"]

    with open("posts.csv", "w", newline="") as f:

        writer = csv.DictWriter(f, fieldnames=fields)

        writer.writeheader()

        for post in posts:
            writer.writerow({
                "id": post["id"],
                "title": post["title"],
                "body": post["body"]
            })

    with open("posts.csv") as file:

        reader = csv.DictReader(file)

        print("\nPosts with titles containing more than 5 words:\n")

        for row in reader:

            if len(row["title"].split()) > 5:

                print("ID:", row["id"])
                print("Title:", row["title"])

