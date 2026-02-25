import requests
import json

url = "https://movies.umairlab.com/api/search"
payload = {
    "query": "inception",
    "type": "movie",
    "years": "2010-2015",
    "quantity": 1
}
headers = {
    "Content-Type": "application/json"
}

try:
    response = requests.post(url, json=payload, headers=headers)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        if data['results']:
            print(f"Keys: {data['results'][0].keys()}")
        print(json.dumps(data, indent=2))
    else:
        print(f"Error: {response.text}")
except Exception as e:
    print(f"Exception: {e}")
