import requests

url="https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)
data = response.json()

for user in data[:5] :
    print(f"id: {user['id']} - title: {user['title']}")00