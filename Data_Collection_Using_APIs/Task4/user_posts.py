
import requests,csv

user_url = "https://jsonplaceholder.typicode.com/users/3"

response = requests.get(user_url)

if response.status_code == 200:

    user = response.json()

    print("Name:", user["name"])
    print("City:", user["address"]["city"])
    print("Company:", user["company"]["name"])


posts_url = "https://jsonplaceholder.typicode.com/posts"

params = {
    "userId": 3
}

response = requests.get(posts_url, params=params)

if response.status_code == 200:

    posts = response.json()

    print("Total Posts:", len(posts))

    for post in posts:
        print("Post ID:", post["id"])
        print("Title:", post["title"])
