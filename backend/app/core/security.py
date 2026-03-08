from base64 import b64decode, b64encode


def encrypt_secret(value: str) -> str:
    return b64encode(value.encode()).decode()


def decrypt_secret(value: str) -> str:
    return b64decode(value.encode()).decode()
