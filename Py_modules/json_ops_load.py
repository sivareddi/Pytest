import json

with open("example.json", "r") as file_reader:
    data = json.load(file_reader)
    print(type(data))
    print(data)
    print(data.keys())
    print(data.values())
    print(data.items())
print("----------------------------------------")
for key, value in data.items():
    print(key, " : " , value)