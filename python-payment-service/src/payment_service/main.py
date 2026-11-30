
from monorepo_common import normalize_name


def create_payment(customer, amount):
    if amount <= 0:
        raise ValueError("Payment amount must be positive")

    return {
        "customer": normalize_name(customer),
        "amount": round(amount, 2),
        "currency": "INR",
        "status": "SUCCESS"
    }


if __name__ == "__main__":
    payment = create_payment(" John Doe ", 1500)
    print(payment)
