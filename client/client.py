import requests

url = "http://127.0.0.1:8000/api/chain"
data = {"message": "Bonjour microservices"}

response = requests.post(url, json=data)
print(response.json())
