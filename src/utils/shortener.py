import secrets
import string

# Characters for Base62 encoding
BASE62_ALPHABET = string.ascii_letters + string.digits

def create_random_key(length: int = 7) -> str:
    """
    Generates a random string of a given length using Base62 characters.
    """
    chars = [secrets.choice(BASE62_ALPHABET) for _ in range(length)]
    return "".join(chars)
