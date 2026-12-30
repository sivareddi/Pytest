import pytest

#E-commerce order validation
#Testing an e-commerce application.

#The business requirement is:
    #- Orders above ₹10,000 should be accepted.
    #- Orders below ₹10,000 should be accepted.
    #- Zero-value orders should be rejected.
    #- Negative-value orders should be rejected.

def validate_order(order_amount1):
    if order_amount1 <= 0:
        return False
    else:
        return True

@pytest.mark.parametrize("order_amount, expected_result", [
    (15000, True),
    (5000, True),
    (0, False),
    (-1000, False),
    (10000, True)])

def test_order_amount_validation(order_amount, expected_result):
    actual_result = validate_order(order_amount)
    assert actual_result == expected_result