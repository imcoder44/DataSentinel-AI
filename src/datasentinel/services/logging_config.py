
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from src.datasentinel.config import get_settings


def setup_logging() -> logging.Logger:

    settings = get_settings()

    log_path = Path(settings.log_dir)
    log_path.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("datasentinel")

    logger.setLevel(settings.log_level)
    logger.propagate = False

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    file_handler = RotatingFileHandler(
        log_path / "datasentinel.log",
        maxBytes=2 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
