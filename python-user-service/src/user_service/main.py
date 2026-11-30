
from monorepo_common import normalize_name


def create_user(name, email):
    return {
        "name": normalize_name(name),
        "email": email.lower(),
        "status": "ACTIVE"
    }


if __name__ == "__main__":
    user = create_user(" John Doe ", "JOHN@EXAMPLE.COM")
    print(user)
