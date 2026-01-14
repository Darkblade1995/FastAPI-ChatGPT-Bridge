import requests


url = "http://127.0.0.1:8080/chat"
data = {"message": "Hello ChatGPT, can you summarize Python in one sentence?"}

response = requests.post(url, json=data)

if response.status_code == 200:
    print(" Response:", response.json()["reply"])
else:
    print(" Error:", response.status_code, response.text)