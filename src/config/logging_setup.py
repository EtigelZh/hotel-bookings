import os
import sys

from loguru import logger


def setup_logging():
    level = os.getenv("LOG_LEVEL", "INFO")

    logger.remove()

    logger.add(
        sys.stdout,
        level=level,
        format=(
            "<green>{time:HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:"
            "<cyan>{function}</cyan> | "
            "<level>{message}</level> | "
            "{extra}"
        ),
    )

    logger.add(
        "src/logs/app.log",
        level=level,
        rotation="10 MB",
        retention="7 days",
        compression="zip",
        enqueue=True,
    )

    return logger
