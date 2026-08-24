import os
import sys

from loguru import logger


def setup_logging():
    env = os.getenv("APP_ENV", "dev")
    level = os.getenv("LOG_LEVEL", "INFO")

    logger.remove()

    if env == "prod":
        logger.add(
            sys.stdout,
            level=level,
            serialize=True,
            enqueue=True,
        )
    else:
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
        "logs/app.log",
        level=level,
        rotation="10 MB",
        retention="7 days",
        compression="zip",
        serialize=(env == "prod"),
        enqueue=True,
    )

    return logger
