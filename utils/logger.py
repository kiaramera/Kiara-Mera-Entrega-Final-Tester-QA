import logging
import os


class Logger:

    _logger = None

    @staticmethod
    def get_logger():

        if Logger._logger is not None:
            return Logger._logger

        # Crear carpeta reports si no existe
        os.makedirs("reports", exist_ok=True)

        logger = logging.getLogger("AutomationFramework")
        logger.setLevel(logging.INFO)

        # Evita agregar handlers duplicados
        if not logger.handlers:

            # Formato del log
            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)-8s | %(message)s",
                datefmt="%d/%m/%Y %H:%M:%S"
            )

            # Archivo
            file_handler = logging.FileHandler(
                "reports/execution.log",
                encoding="utf-8"
            )
            file_handler.setFormatter(formatter)

            # Consola
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)

            logger.addHandler(file_handler)
            logger.addHandler(console_handler)

        Logger._logger = logger

        return logger