import copy
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from colorama import Fore, Style, init

init(autoreset=True)

LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"


class ColorLogs(logging.Formatter):

    COLORS = {
        logging.DEBUG: Fore.BLUE,
        logging.INFO: Fore.GREEN,
        logging.WARNING: Fore.YELLOW,
        logging.ERROR: Fore.RED,
        logging.CRITICAL: Fore.RED + Style.BRIGHT
    }

    def format(self, record):
        cp_record = copy.copy(record)
        color = self.COLORS.get(cp_record.levelno, "")
        cp_record.levelname = f"{color}{cp_record.levelname}{Style.RESET_ALL}"
        return super().format(cp_record)


def get_logger(name: str = __name__) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:
        logger.addHandler(_get_handler())
        logger.addHandler(_get_file_handler(f"logs/{__name__}.log"))
    logger.propagate = False
    return logger


def _get_handler() -> logging.Handler:
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(ColorLogs(LOG_FORMAT))
    return console_handler

def _get_file_handler(log: str)-> logging.Handler:
    Path(log).parent.mkdir(parents=True, exist_ok=True)
    file_handler = RotatingFileHandler(
        log,
        maxBytes = 5 * 1024 * 1024,
        backupCount = 5,
        encoding = "utf-8"
    )
    file_handler.setFormatter(ColorLogs(LOG_FORMAT))
    return file_handler