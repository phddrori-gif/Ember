from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    """
    Global application configuration.

    Values are loaded from .env
    """

    assistant_name: str = "EdgeAssistant"

    debug: bool = False


    # AI

    llm_provider: str = "ollama"

    llm_model: str = "qwen2.5:3b"


    # Features

    memory_enabled: bool = True

    camera_enabled: bool = False

    voice_enabled: bool = False


    # Logging

    log_level: str = "INFO"



    class Config:

        env_file = ".env"



@lru_cache
def get_settings():

    return Settings()
