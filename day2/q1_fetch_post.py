
import requests
import json

# API URL
url = "https://jsonplaceholder.typicode.com/posts"

# Fetch data from API
response = requests.get(url)

# Check response status
if response.status_code == 200:

    # Convert response into JSON
    posts = response.json()

    # Save data into a file
    with open("posts.json", "w") as file:
        json.dump(posts, file, indent=4)

    print("Posts fetched successfully!")
    print("Total posts:", len(posts))

else:
    print("Error fetching posts:", response.status_code)
