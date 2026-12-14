"""Runtime configuration loaded from environment variables."""
import os


BASE_URL = os.getenv("BASE_URL", "https://the-internet.herokuapp.com")
LOGIN_URL = f"{BASE_URL.rstrip('/')}/login"
VALID_USERNAME = os.getenv("VALID_USERNAME", "tomsmith")
VALID_PASSWORD = os.getenv("VALID_PASSWORD", "SuperSecretPassword!")
INVALID_PASSWORD = os.getenv("INVALID_PASSWORD", "wrong-password")
IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "0"))
EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "10"))
HEADLESS = os.getenv("HEADLESS", "true").lower() in {"1", "true", "yes"}
