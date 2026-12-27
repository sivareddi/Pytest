import pytest

@pytest.mark.sanity
def test_a1():
    assert 4!= 3
    assert 4 > 3

def test_a2():
    assert 1
@pytest.mark.edgecases
def test_a3():
    assert 0        #Fail, 0 is considered as Fail

def test_a4():
    assert True
@pytest.mark.edgecases
def test_a5():
    assert False    ##Fail, False is considered as Fail

def test_a6():
    assert "abcd" == 'abcd' #Pass

def test_a7():
    assert "abc" == 'abcd'  # Fail

def test_a8():
    assert (3-1)*(4/2) == 4.0   # Pass

def test_a9():
    assert 2 in divmod(9,5) #Fail Out put as a set with (dividend, reminder) - (1,4)

def test_a10():
    assert 1 in divmod(9,5)  #Pass Out put as a set with (dividend, reminder) - (1,4)

@pytest.mark.stringcases
def test_a11():
    assert 'put' in "This is pytest" #Fail

@pytest.mark.stringcases
def test_a12():
    assert 'pyt' in "This is pytest" #Pass
@pytest.mark.stringcases
def test_a13():
    assert 'put' in "This is pytest"     # This is Fail
    assert 'pyt' in "This is pytest"     # Pass: If one of the assertions fail in a test, test as a whole is marked as Fail.

def test_a14():
    assert 2 in [4, 5, 2, 1, 6, 2]  # Pass - Checking for a number in List is allowed

def test_a15():
    assert [1, 2] in [1, 2, 3, 4, 2, 1]  # Fail, checking a sub-list in a list is not allowed

def test_a16():
    assert [1,2,5] < [1,2,6,8]  # Pass, it compares 1 == 1, 2 == 2, 5 < 6 and stops, as all are conditions are true, it evaluates to True

def test_a17():
    assert [1,6] < [1, 5, 6] # Fail, it compares 1 == 1, 6 < 5 - this condition fails and assertion Fails.

