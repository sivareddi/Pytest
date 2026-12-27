import pytest

@pytest.mark.parametrize('test_input', [82, 75, 45, 68])
def test_param01(test_input):
    assert test_input > 50

@pytest.mark.parametrize('test_input', ["python" , "program", "language", "easy"])
def test_param02(test_input):
    print(test_input, " : ", len(test_input))
    assert len(test_input) > 5