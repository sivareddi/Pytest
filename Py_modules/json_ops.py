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

print("Convert python dict to JSON")
resultJSON = json.dumps(dataDict, sort_keys=True, indent=4)
print(resultJSON)
print(type(resultJSON) == str)