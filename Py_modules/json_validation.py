import json

def validateJSON(jsonstr):
    try:
        json.loads(jsonstr)
    except ValueError as err:
        return False
    return True

jsonstring_1 = """{   "name": "Raj",
                    "salary": 25000,
                    ""email: "raj@mymail.com",}"""

isValid = validateJSON(jsonstring_1)
print("Valid JSON? ", isValid)

jsonstring_2 = """{   "name": "Raj",
                    "salary": 25000,
                    "email": "raj@mymail.com"}"""

isValid = validateJSON(jsonstring_2)
print("Valid JSON? ", isValid)