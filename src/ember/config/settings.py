from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Global Ember configuration.

    Values are loaded from environment variables
    or a .env file.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra="ignore",
    )


    # Identity

    ember_name: str = "Ember"


    # Runtime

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



@lru_cache
def get_settings() -> Settings:

    return Settings()
