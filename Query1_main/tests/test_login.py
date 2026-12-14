"""End-to-end tests for the login workflow."""
import logging

import pytest

from config import settings
from pages.login_page import LoginPage


LOGGER = logging.getLogger(__name__)


def test_login_with_valid_credentials(driver):
    """A valid user should be able to access the secure area."""
    login_page = LoginPage(driver).open()
    login_page.login(settings.VALID_USERNAME, settings.VALID_PASSWORD)

    message = login_page.get_flash_message()
    assert "You logged into a secure area!" in message
    assert login_page.is_secure_area_displayed()
    LOGGER.info("Valid login test passed.")


def test_login_with_invalid_password(driver):
    """An invalid password should not grant access to the secure area."""
    login_page = LoginPage(driver).open()
    login_page.login(settings.VALID_USERNAME, settings.INVALID_PASSWORD)

    message = login_page.get_flash_message()
    assert "Your password is invalid!" in message
    assert not login_page.is_secure_area_displayed()
    LOGGER.info("Invalid password test passed.")
