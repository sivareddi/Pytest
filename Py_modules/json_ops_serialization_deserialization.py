import json

dataDict = {
    "sampleString": "Great Automation Framework",
    "sampleList": ["Good", "Better", "Best"],
    "sampleTuple": ("Python", "Pytest", "Automation"),
    "sampleObj": {"platform": "Udemy", "Valuable": True},
    "sampleInteger": 555,
    "booleanValue": True,
    "noneValue": None
}

print("Serialization - Convert python dict to JSON")
resultJSON = json.dumps(dataDict, sort_keys=True, indent=4)
# resultJSON - JSON format (which is a str)
print(resultJSON)
print(type(resultJSON) == str)

print("De-serialization of a JSON string (but Not HTTP request.Response object")
dataDict2 = json.loads(resultJSON)
print(dataDict2)
print(type(dataDict2))