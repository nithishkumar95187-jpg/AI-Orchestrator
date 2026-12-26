
import requests

url = "https://jsonplaceholder.typicode.com/posts"

new_task = {
    "title": "Learn AI Orchestration",
    "body": "Building my first AI agent system",
    "userId": 1
}

response = requests.post(url, json=new_task)

print("Status Code:", response.status_code)
print("Server Response:", response.json())
