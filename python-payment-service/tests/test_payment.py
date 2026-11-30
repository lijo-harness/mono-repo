
import pytest

from payment_service.main import create_payment


def test_create_payment():
    payment = create_payment(" John Doe ", 1500)

    assert payment["customer"] == "John Doe"
    assert payment["amount"] == 1500
    assert payment["currency"] == "INR"
    assert payment["status"] == "SUCCESS"


def test_invalid_payment():
    with pytest.raises(ValueError):
        create_payment("John Doe", -100)
