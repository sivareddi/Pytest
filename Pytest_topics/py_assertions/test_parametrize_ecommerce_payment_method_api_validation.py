import pytest

@pytest.mark.parametrize("amount, payment_method, expected_status", [
    (5000, "Card", 200),
    (2500, "UPI", 200),
    (0, "Card", 400),
    (-500, "UPI", 400),
    (1000, "Bitcoin", 400)
], ids=[
    "Valid_Card_Payment",
    "Valid_UPI_Payment",
    "Zero_Amount_Rejected",
    "Negative_UPI_Payment",
    "Unsupported_Payment_Method"
])

def test_ecommerce_payment_api_validation(amount, payment_method, expected_status):
    actual_status = process_payment(amount, payment_method)
    assert actual_status ==  expected_status

def process_payment(amount1, payment_method1):
    if amount1 <= 0:
        return 400
    elif payment_method1 not in ["Card", "UPI"]:
        return 400
    else:
        return 200