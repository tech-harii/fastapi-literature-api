import bcrypt

# Hash a plain text password before saving to the DB
def hash_password(password: str) -> str:
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    return hashed_bytes.decode('utf-8')

def verify(plain_pwd: str, hashed_pwd: str) -> bool:

    plain_bytes = plain_pwd.encode('utf-8')
    hashed_bytes = hashed_pwd.encode('utf-8')
    
    return bcrypt.checkpw(plain_bytes, hashed_bytes)