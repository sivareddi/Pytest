import requests

#url = "https://www.google.com/search?q=pytest+tutorial"
#r = requests.get(url)
#print(r.text)

url = 'https://reqres.in/api/users'
response = requests.get(url)
print("status code: ", response.status_code)
print("Response Headers : ", response.headers)
print("Request headers", response.request.headers)
print(response.text)
print(response.json())

