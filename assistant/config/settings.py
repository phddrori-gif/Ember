from functools import lru_cache
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Global Ember configuration.

    Loaded from .env
    """

    # Identity

    assistant_name: str = "Ember"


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



    @field_validator(
        "log_level"
    )
    @classmethod
    def validate_log_level(cls, value):

        allowed = [
            "DEBUG",
            "INFO",
            "WARNING",
            "ERROR"
        ]

        value = value.upper()

        if value not in allowed:

            raise ValueError(
                f"Invalid log level '{value}'. "
                f"Choose from {allowed}"
            )

        return value



    class Config:

        env_file = ".env"

        extra = "ignore"



@lru_cache
def get_settings():

    return Settings()
