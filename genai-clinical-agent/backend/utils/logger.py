import logging
import os
from logging.handlers import RotatingFileHandler

# 📂 Log directory
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "app.log")


def setup_logger(name: str = "app_logger") -> logging.Logger:
    """
    Setup and return a configured logger
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Avoid duplicate handlers
    if logger.handlers:
        return logger

    # 📝 File handler with rotation
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=3,
        encoding="utf-8"
    )
    file_handler.setLevel(logging.INFO)

    # 🖥️ Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # 🎨 Formatter
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    # ➕ Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


# ✅ Global logger instance
logger = setup_logger()