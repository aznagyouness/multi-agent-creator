# src/my_chef_cooking/helpers/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    # Remove extra quotes and fix formatting
    DEEPSEEK_API_KEY: str
    DEEPSEEK_API_URL: str
        
    GENERATION_MODEL_ID: str
    GENERATION_DAFAULT_TEMPERATURE: float 
    GENERATION_DAFAULT_MAX_TOKENS: int 

    INPUT_DAFAULT_MAX_CHARACTERS: int 
    EMBEDDING_MODEL_ID : str
    EMBEDDING_MODEL_SIZE: int 

    model_config = SettingsConfigDict(
        env_file=".env",
    )

def get_settings():
    return Settings()


