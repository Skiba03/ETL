import logging
from pathlib import Path

def setup_logger():
    """
    Налаштування системи логування ETL-конвеєра.
    """

    project_dir = Path(__file__).resolve().parent.parent
    logs_dir = project_dir / "logs"

    logs_dir.mkdir(exist_ok=True)

    log_file = logs_dir / "etl.log"

    logger = logging.getLogger("ETL")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        file_handler = logging.FileHandler(
            log_file,
            encoding="utf-8"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger
