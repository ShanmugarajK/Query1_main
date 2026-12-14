"""Centralized Selenium locators for the login page."""
from selenium.webdriver.common.by import By


class LoginLocators:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, 'button[type="submit"]')
    FLASH_MESSAGE = (By.ID, "flash")
