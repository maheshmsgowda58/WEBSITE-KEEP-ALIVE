"""
Daily website keep-alive automation.

Visits configured websites and records their availability.
"""

import logging
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

from config.websites import WEBSITES


BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "keep_alive.log"

TIMEOUT = 30

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
    ],
)

logger = logging.getLogger(__name__)


def visit_website(url: str) -> bool:
    """Visit a website and record its response."""

    start_time = time.perf_counter()

    try:
        response = requests.get(
            url,
            timeout=TIMEOUT,
            allow_redirects=True,
            headers={
                "User-Agent": "WebsiteKeepAlive/1.0",
            },
        )

        elapsed = time.perf_counter() - start_time

        if response.ok:
            logger.info(
                "SUCCESS | %s | Status: %s | Response: %.2fs",
                url,
                response.status_code,
                elapsed,
            )
            return True

        logger.warning(
            "HTTP ERROR | %s | Status: %s | Response: %.2fs",
            url,
            response.status_code,
            elapsed,
        )
        return False

    except requests.RequestException as error:
        elapsed = time.perf_counter() - start_time

        logger.error(
            "FAILED | %s | Error: %s | Response: %.2fs",
            url,
            error,
            elapsed,
        )
        return False


def main() -> None:
    """Execute the website keep-alive process."""

    execution_time = datetime.now(timezone.utc).isoformat()

    logger.info("=" * 60)
    logger.info("WEBSITE KEEP-ALIVE AUTOMATION STARTED")
    logger.info("Execution time (UTC): %s", execution_time)
    logger.info("Total websites: %s", len(WEBSITES))
    logger.info("=" * 60)

    successful = 0
    failed = 0

    for url in WEBSITES:
        if visit_website(url):
            successful += 1
        else:
            failed += 1

    logger.info("-" * 60)
    logger.info("EXECUTION SUMMARY")
    logger.info("Total: %s", len(WEBSITES))
    logger.info("Successful: %s", successful)
    logger.info("Failed: %s", failed)
    logger.info("WEBSITE KEEP-ALIVE AUTOMATION COMPLETED")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()
