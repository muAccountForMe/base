import logging

def get_logger(
        cons_levl = "DEBUC",
        file_levl = "ERROR",
        name_log  = "base",
        name_file = "base.log"
    ):

    logger = logging.getLogger( name_log )
    logger.setLevel( )

    if not logger.handlers:
        console_handler = logging.StreamHandler()
        file_handler = logging.FileHandler(
            name_file, maxBytes = 1024 * 1024, backupCount = 9, encoding="utf-8"
        )

        console_fmt = logging.Formatter("%(levelname)s - %(message)s")

        file_fmt = logging.Formatter(
            "%(asctime)s %(levelname)-9s %(filename)-10s %(lineno)-3d %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        console_handler.setFormatter( console_fmt )
        console_handler.logger.setLevel( cons_levl )

        file_handler.setFormatter( file_fmt )
        file_handler.logger.setLevel( file_levl )

        logger.addHandler( console_handler )
        logger.addHandler( file_handler )

    return logger
