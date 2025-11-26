import requests
import json

url = "http://localhost:8000/analyze"
data = {"symptoms": "headache and fever"}
headers = {"Content-Type": "application/json"}

with open("api_error.txt", "w") as f:
    try:
        response = requests.post(url, json=data, headers=headers)
        f.write(f"Status Code: {response.status_code}\n")
        f.write(f"Response: {response.text}\n")
    except Exception as e:
        f.write(f"Error: {e}\n")
