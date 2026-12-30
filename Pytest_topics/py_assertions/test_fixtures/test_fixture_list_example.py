import pytest

@pytest.fixture()
def setup_list():
    print("\n in fixtures... \n")
    city = ["New York", "London", "Riyadh", "Singapore", "Mumbai"]
    return city  # fixture may or may not return value. It is not mandatory

def test_getitem(setup_list):
    print(setup_list[:])
    print(setup_list[1:3])
    assert setup_list[0] == "New York"
    assert setup_list[::2] == ["New York", "Riyadh", "Mumbai"]

def my_reverse_list(lst):
    lst.reverse()
    return lst

def test_reverse_list(setup_list):
    assert setup_list[::-2] == ["Mumbai", "Riyadh", "New York"]
    assert setup_list[::-1] == my_reverse_list(setup_list)


