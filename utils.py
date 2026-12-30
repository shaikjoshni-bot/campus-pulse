
import logging
from pathlib import Path

LOG_DIR = Path(__file__).parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "project.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)


def log_info(message):
    logging.info(message)


def log_error(message):
    logging.error(message)


def log_warning(message):
    logging.warning(message)


def divide_numbers(a, b):
    try:
        result = a / b
        return result

    except ZeroDivisionError:
        log_error("Division by zero attempted")
        return None

    except Exception as error:
        log_error(str(error))
        return None


if __name__ == "__main__":
    log_info("Campus Pulse project started")
    log_info("Data processing completed")

    print("Division result:", divide_numbers(10, 2))
    print("Error handling test:", divide_numbers(10, 0))

    print("Logging and error handling tested!")
