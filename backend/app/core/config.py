import os
from pathlib import Path
from typing import List

# Base Directory Resolution
BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Settings:
    PROJECT_NAME: str = "VeriMedia Forensics API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Environment mode: development, staging, production
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    
    # Secret Key for JWT & Hash HMAC
    SECRET_KEY: str = os.getenv("SECRET_KEY", "verimedia_forensics_super_secure_jwt_secret_key_2026_xyz")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1440")) # 24 hours
    
    # Database Configuration (Domain-Independent)
    # Default to local SQLite on D:\ drive; seamlessly switchable to PostgreSQL via DATABASE_URL
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL", 
        f"sqlite:///{BASE_DIR / 'verimedia.db'}"
    )
    
    # Storage & Upload Paths
    UPLOAD_DIR: Path = BASE_DIR / "uploads"
    REPORTS_DIR: Path = BASE_DIR / "reports"
    MAX_UPLOAD_SIZE_MB: int = int(os.getenv("MAX_UPLOAD_SIZE_MB", "100")) # 100 MB max
    
    # CORS Origins (Configurable for Domain Independence)
    CORS_ALLOWED_ORIGINS: List[str] = [
        origin.strip() 
        for origin in os.getenv(
            "CORS_ALLOWED_ORIGINS", 
            "http://localhost:3000,http://localhost:8000,http://127.0.0.1:3000,http://127.0.0.1:8000"
        ).split(",") if origin.strip()
    ]
    
    # Public & Domain Configuration
    BACKEND_PUBLIC_URL: str = os.getenv("BACKEND_PUBLIC_URL", "http://localhost:8000")
    FRONTEND_PUBLIC_URL: str = os.getenv("FRONTEND_PUBLIC_URL", "http://localhost:3000")
    
    # Forensic Thresholds
    THRESHOLD_AI_GENERATED: float = 0.75
    THRESHOLD_AI_MANIPULATED: float = 0.70
    THRESHOLD_AUTHENTIC: float = 0.35
    INCONCLUSIVE_UNCERTAINTY_MARGIN: float = 0.15

settings = Settings()

# Ensure directories exist
settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
settings.REPORTS_DIR.mkdir(parents=True, exist_ok=True)

