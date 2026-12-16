
import requests
import csv

url = "https://jsonplaceholder.typicode.com/comments"

response = requests.get(url)

if response.status_code == 200:

    comments = response.json()

    fields = ["id", "postId", "email", "body"]

    with open("comments.csv", "w", newline="") as f:

        writer = csv.DictWriter(f, fieldnames=fields)

        writer.writeheader()

        for comment in comments:
            writer.writerow({
                "id": comment["id"],
                "postId": comment["postId"],
                "email": comment["email"],
                "body": comment["body"]
            })

    domain_count = {}
    longest_comment = None

    with open("comments.csv") as file:

        reader = csv.DictReader(file)

        for row in reader:
            email = row["email"]
            extension = "." + email.split("@")[-1].split(".")[-1]
            if extension in domain_count:
                domain_count[extension] += 1
            else:
                domain_count[extension] = 1

            if longest_comment is None:
                longest_comment = row

            elif len(row["body"]) > len(longest_comment["body"]):
                longest_comment = row

    for domain, count in domain_count.items():
        print(domain, ":", count)

    if longest_comment is not None:
        print("Comment ID:", longest_comment["id"])
        print("Email:", longest_comment["email"])
        print("Character Length:", len(longest_comment["body"]))