import pytest

@pytest.mark.parametrize('test_input', [82, 75, 45, 68])
def test_param01(test_input):
    assert test_input > 50  # 45 > 50 fails

@pytest.mark.parametrize('test_input2', ["python" , "program", "language", "easy"])
def test_param02(test_input2):
    print(test_input2, " : ", len(test_input2))
    assert len(test_input2) > 5 # length of "easy" is 4 - This fails with 4 > 5



