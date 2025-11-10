import bcrypt

def hash_password(plain: str) -> bytes:
    if isinstance(plain, str):
        plain = plain.encode('utf-8')
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(plain, salt)

def verify_password(plain: str, hashed: bytes) -> bool:
    if isinstance(plain, str):
        plain = plain.encode('utf-8')
    return bcrypt.checkpw(plain, hashed)
