import logging
from pathlib import Path

from ember.config.settings import get_settings


def setup_logging():

    settings = get_settings()


    log_directory = Path("logs")

    log_directory.mkdir(
        exist_ok=True
    )


    level = getattr(
        logging,
        settings.log_level.upper(),
        logging.INFO
    )


    formatter = logging.Formatter(
        "%(asctime)s | "
        "%(levelname)-8s | "
        "%(name)s | "
        "%(message)s"
    )


    file_handler = logging.FileHandler(
        log_directory / "ember.log"
    )

    file_handler.setFormatter(
        formatter
    )


    console_handler = logging.StreamHandler()

    console_handler.setFormatter(
        formatter
    )


    root_logger = logging.getLogger()

    root_logger.setLevel(
        level
    )


    # Avoid duplicate handlers
    if not root_logger.handlers:

        root_logger.addHandler(
            file_handler
        )

        root_logger.addHandler(
            console_handler
        )
