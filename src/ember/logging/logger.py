import logging


def get_logger(name: str) -> logging.Logger:
    """
    Returns a named Ember logger.

    Every subsystem should use its own logger.
    """

    return logging.getLogger(
        f"ember.{name}"
    )
