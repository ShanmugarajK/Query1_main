"""Page object for https://the-internet.herokuapp.com/login."""
import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings
from config.locators import LoginLocators


class LoginPage:
    """Encapsulates login-page locators and user interactions."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, settings.EXPLICIT_WAIT)
        self.logger = logging.getLogger(self.__class__.__name__)

    def open(self):
        self.logger.info("Opening login page: %s", settings.LOGIN_URL)
        self.driver.get(settings.LOGIN_URL)
        self.wait.until(EC.visibility_of_element_located(LoginLocators.USERNAME))
        return self

    def login(self, username, password):
        """Reusable login method for both valid and invalid credentials."""
        self.logger.info("Submitting login form for username '%s'", username)
        self.wait.until(
            EC.visibility_of_element_located(LoginLocators.USERNAME)
        ).clear()
        self.driver.find_element(*LoginLocators.USERNAME).send_keys(username)
        self.driver.find_element(*LoginLocators.PASSWORD).clear()
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys(password)
        self.wait.until(
            EC.element_to_be_clickable(LoginLocators.SUBMIT_BUTTON)
        ).click()
        return self

    def get_flash_message(self):
        """Return the visible status/error message after form submission."""
        try:
            message = self.wait.until(
                EC.visibility_of_element_located(LoginLocators.FLASH_MESSAGE)
            ).text
            self.logger.info("Login response received: %s", message.strip())
            return message
        except TimeoutException:
            self.logger.exception("Login response message did not appear.")
            raise

    def is_secure_area_displayed(self):
        return "/secure" in self.driver.current_url
