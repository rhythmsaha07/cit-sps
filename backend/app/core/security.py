from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.core.config import settings

# Set up bcrypt password hashing
# bcrypt is one-way: you can hash a password but not reverse it
# When a user logs in, you hash their input and compare to the stored hash
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Check login: does the entered password match the stored hash?
    
    Example:
        stored hash in DB: "$2b$12$abc..."
        user types: "mypassword123"
        verify_password("mypassword123", "$2b$12$abc...") → True or False
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Hash a password before saving to database.
    NEVER save plain text passwords.
    
    Example:
        get_password_hash("mypassword123") → "$2b$12$randomsalt..."
    """
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT token that the frontend stores and sends with every request.
    
    JWT = JSON Web Token. It's a string with 3 parts separated by dots:
    header.payload.signature
    
    The payload contains user info (user ID, role).
    The signature proves the server created it (using SECRET_KEY).
    
    data example: {"sub": "user123", "role": "admin"}
    """
    to_encode = data.copy()
    
    expire = datetime.utcnow() + (
        expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    
    # jwt.encode creates the signed token string
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str) -> Optional[dict]:
    """
    Verify and decode a JWT token from an incoming request.
    
    Returns the payload dict if the token is valid and not expired.
    Returns None if the token is invalid, tampered with, or expired.
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        # JWTError covers: expired tokens, bad signature, malformed token
        return None