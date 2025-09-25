from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    debug: bool = False
    api_v1_str: str = "/api/v1"
    project_name: str = "API Service"
    version: str = "1.0.0"
    
    database_url: str
    database_url_test: Optional[str] = None
    
    name_db: str
    db_user: str
    db_password: str
    
    db_pool_size: int = 5
    db_max_overflow: int = 10
    db_echo: bool = False
    
    log_level: str = "INFO"
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
