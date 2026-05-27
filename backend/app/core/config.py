from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """
    All configuration for the app lives here.
    pydantic-settings automatically reads values from the .env file.
    
    Example: if .env has SECRET_KEY=abc123
    then settings.SECRET_KEY will equal "abc123"
    """
    
    # Basic app info
    APP_NAME: str = "CIT-SPS"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False

    # JWT Security settings
    # SECRET_KEY is used to sign tokens — must be a long random string
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    # Token expires after 24 hours (60 min × 24)
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    # MongoDB connection
    MONGODB_URL: str
    DB_NAME: str = "cit_sps"

    # CORS — list of frontend URLs allowed to call this API
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
    ]

    # AI Keys
    OPENAI_API_KEY: str = ""

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Create ONE shared instance of Settings
# Every file imports THIS object — never create Settings() directly
settings = Settings()