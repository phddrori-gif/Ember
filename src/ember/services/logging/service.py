import logging


class LoggerService:

    def __init__(
        self,
        name="ember"
    ):

        logging.basicConfig(
            level=logging.INFO,
            format=(
                "%(asctime)s | "
                "%(levelname)s | "
                "%(name)s | "
                "%(message)s"
            )
        )

        self._logger = logging.getLogger(
            name
        )


    def get(
        self,
        subsystem: str
    ) -> logging.Logger:

        return logging.getLogger(
            f"ember.{subsystem}"
        )



    def info(
        self,
        message: str,
        *args
    ):

        self._logger.info(
            message,
            *args
        )



    def warning(
        self,
        message: str,
        *args
    ):

        self._logger.warning(
            message,
            *args
        )



    def error(
        self,
        message: str,
        *args
    ):

        self._logger.error(
            message,
            *args
        )



    def exception(
        self,
        message: str,
        *args
    ):

        self._logger.exception(
            message,
            *args
        )
