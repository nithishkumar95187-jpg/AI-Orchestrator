
import requests

# API URL
url = "https://jsonplaceholder.typicode.com/posts/1"

# Send GET request
response = requests.get(url)

# Check status
print("Status Code:", response.status_code)

# Convert response into Python data
data = response.json()

# Display information
print("Post Title:", data["title"])
print("Post Body:", data["body"])
