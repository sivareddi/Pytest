import pytest

@pytest.mark.parametrize('test_input', [82, 75, 45, 68])
def test_param01(test_input):
    assert test_input > 50  # 45 > 50 fails

@pytest.mark.parametrize('test_input2', ["python" , "program", "language", "easy"])
def test_param02(test_input2):
    print(test_input2, " : ", len(test_input2))
    assert len(test_input2) > 5 # length of "easy" is 4 - This fails with 4 > 5


def login(username1, password1):
    match username1, password1:
        case ("admin", "admin123"):
            return 200
        case ("wrong", "admin123"):
            return 401
        case ("admin", "wrong123"):
            return 401
        case ("", ""):
            return 400

@pytest.mark.parametrize("username, password, expected_status", [
    ("admin", "admin123", 200),
    ("wrong", "admin123", 401),
    ("admin", "wrong123", 401),
    ("", "", 400)
])

def test_login(username, password, expected_status):
    actual_status = login(username, password)
    assert actual_status == expected_status
