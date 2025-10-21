import requests
import os
import json

url = "https://api.openai.com/v1/moderations"
headers = {
  "Content-Type": "application/json",
  "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"
}
data = {
  "input": "Sample text goes here"
}

response = requests.post(url, headers=headers, json=data)
print(json.dumps(response.json(), indent=2))