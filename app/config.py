"""
Configuration settings for the application.
"""
import logging
from pydantic_settings import BaseSettings
from typing import Optional

logger = logging.getLogger(__name__)


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    database_url: Optional[str] = None
    postgres_user: str = "matilda_user"
    postgres_password: str = "matilda_password"
    postgres_db: str = "matilda_db"
    postgres_host: str = "db"
    postgres_port: int = 5432
    
    # JWT Settings
    secret_key: str = "your-secret-key-change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    @property
    def get_database_url(self) -> str:
        """
        Get database URL, either from DATABASE_URL or construct from components.
        
        Returns:
            Database connection URL
        """
        if self.database_url:
            return self.database_url
        return f"postgresql://{self.postgres_user}:{self.postgres_password}@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


def get_settings() -> Settings:
    """
    Get application settings.
    
    Returns:
        Settings: Application configuration
    """
    logger.info("Loading application settings")
    return Settings()
