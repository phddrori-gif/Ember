import logging
from pathlib import Path

from assistant.config.settings import get_settings



def setup_logging():

    settings = get_settings()


    log_directory = Path("logs")

    log_directory.mkdir(
        exist_ok=True
    )


    logging.basicConfig(

        level=settings.log_level,

        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
        ),

        handlers=[

            logging.FileHandler(
                log_directory / "assistant.log"
            ),

            logging.StreamHandler()

        ]

    )


    return logging.getLogger(
        "EdgeAssistant"
    )
