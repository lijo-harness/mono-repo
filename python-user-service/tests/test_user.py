
from user_service.main import create_user


def test_create_user():
    user = create_user(
        " John Doe ",
        "JOHN@EXAMPLE.COM"
    )

    assert user["name"] == "John Doe"
    assert user["email"] == "john@example.com"
    assert user["status"] == "ACTIVE"
