import logging
from logging.handlers import RotatingFileHandler


def get_logger(
    console_level=None,
    file_level=None,
    name_log="base",
    name_file="base.log",
):
    logger = logging.getLogger(name_log)
    logger.setLevel(logging.DEBUG)
    logger.propagate = False

    if not logger.handlers:
        console_handler = logging.StreamHandler()
        file_handler = RotatingFileHandler(
            name_file, maxBytes=1024 * 1024, backupCount=9, encoding="utf-8"
        )

        console_handler.setFormatter(
            logging.Formatter("%(levelname)s - %(message)s")
        )
        file_handler.setFormatter(
            logging.Formatter(
                "%(asctime)s %(levelname)-9s %(filename)-10s %(lineno)-3d %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
        )

        console_handler.setLevel(
            console_level if isinstance(console_level, int) else logging.INFO
        )
        file_handler.setLevel(
            file_level if isinstance(file_level, int) else logging.ERROR
        )

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger
