import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def get_fernet_instance(password: str):
    password_bytes = password.encode()
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=b'mesocr_static_salt_2026', 
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(password_bytes))
    return Fernet(key)

def encrypt_message(message: str, password: str) -> str:
    f = get_fernet_instance(password)
    return f.encrypt(message.encode()).decode()

def decrypt_message(token: str, password: str) -> str:
    f = get_fernet_instance(password)
    return f.decrypt(token.encode()).decode()