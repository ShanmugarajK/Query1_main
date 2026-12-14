"""Shared browser fixture and test logging configuration."""
import logging
from pathlib import Path

import pytest
from selenium import webdriver

from config import settings


LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)


@pytest.fixture(scope="session", autouse=True)
def configure_logging():
    """Configure readable console and persistent file logs."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler(LOG_DIR / "automation.log", mode="w", encoding="utf-8"),
            logging.StreamHandler(),
        ],
        force=True,
    )


@pytest.fixture
def driver():
    """Create a fresh Chrome browser for each test and always close it."""
    options = webdriver.ChromeOptions()
    if settings.HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(settings.IMPLICIT_WAIT)
    yield browser
    browser.quit()
