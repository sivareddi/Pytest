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

print(response.headers['Content-Type'])
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

URL = "https://httpbin.org/get"
my_params = {"key1": "value1", "key2": "value2"}

r = requests.get(URL, params=my_params)
print(r.url)

for key, value in r.json().items():
    print(key, " : ", value)

#To extract some value for a nested dictionary
print(r.json()["headers"]["Host"])