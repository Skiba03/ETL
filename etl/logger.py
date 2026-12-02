import logging
from pathlib import Path


LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "etl.log"

logger = logging.getLogger("etl_pipeline")
logger.setLevel(logging.INFO)

if not logger.handlers:
    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

logger.propagate = False
