import requests

NEWS_API = "Use_your_API"

r = requests.get(NEWS_API)

print("Status Code:", r.status_code)
print()
print(r.text)