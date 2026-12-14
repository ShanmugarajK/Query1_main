# GenAI Prompt – Refactor Selenium Login Automation

## Role
Act as a Senior Python Test Automation Architect with strong expertise in Selenium WebDriver, Pytest, Page Object Model (POM), maintainable test design, and code quality.

## Objective
Refactor the supplied Selenium login automation into clean, reusable, readable, and maintainable Python automation code. Preserve the original business behavior: open `https://the-internet.herokuapp.com/login`, enter the username and password, submit the form, read the flash message, and verify that a valid login succeeds.

The original project repository is the baseline. Do not replace its purpose or remove its existing core capabilities. Retain its Selenium + Pytest approach, Chrome browser fixture, environment-variable configuration, headless Chrome support, and self-contained HTML reporting unless a change is necessary and clearly explained.

## Refactoring requirements (mandatory)

1. **Page Object Model (POM)**
   - Create a dedicated page class, such as `LoginPage`.
   - Keep browser interactions and page-specific behavior inside the page object.
   - Keep test assertions and test scenarios in the test module.
   - Do not place all automation logic in one test function.

2. **Centralized locators**
   - Store every login-page selector in one dedicated locator module/class.
   - Use Selenium locator tuples such as `(By.ID, "username")`.
   - Do not duplicate selector strings across page methods and tests.

3. **Reusable login method**
   - Implement one reusable method such as `login(username, password)`.
   - Accept credentials as parameters; do not hardcode them inside the method.
   - Reuse the method for successful and unsuccessful login scenarios.

4. **Code smells and maintainability**
   - Identify and remove duplicated code, long methods, magic values, tightly coupled test logic, unclear names, and unnecessary browser operations.
   - Use configuration/environment variables for URL, credentials, and wait settings.
   - Use explicit waits for elements and clickable controls instead of arbitrary sleeps.
   - Ensure browser cleanup happens even when a test fails.
   - Avoid overengineering and unnecessary abstractions.

5. **Readability**
   - Use meaningful class, method, variable, and test names.
   - Follow PEP 8 conventions.
   - Add concise docstrings and comments where they clarify intent.
   - Keep responsibilities separated by module.

6. **Logging**
   - Add Python logging with timestamps, severity, logger name, and useful messages.
   - Log navigation, login submission, received feedback, test outcomes, and failures.
   - Write logs to a predictable log file and the console.
   - Never log passwords or other secrets.

## Preserve and extend project behavior
- Continue using Selenium WebDriver and Pytest.
- Keep a shared browser fixture in `conftest.py`.
- Keep Chrome headless execution configurable.
- Keep the base URL and credentials configurable through environment variables.
- Keep a self-contained HTML test report generated under `reports/report.html`.
- Preserve the successful login assertion: the flash message contains `You logged into a secure area!`.
- Add a negative login test using an invalid password, verifying the expected error and that secure access is not granted.
- Use Selenium Manager where appropriate; do not add an unnecessary driver-management dependency.

## Expected project structure

```text
config/
    locators.py
    settings.py
pages/
    __init__.py
    login_page.py
tests/
    test_login.py
conftest.py
pytest.ini
requirements.txt
README.md
Prompt.md
```

## Input code

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
message = driver.find_element(By.ID, "flash").text
assert "You logged into a secure area!" in message
driver.quit()
```

## Required output from the AI
1. **Refactored code:** provide the complete contents of every required file, not just snippets. Ensure imports and paths are consistent across files.
2. **Prompt.md:** provide this complete reusable prompt as a Markdown file.
3. **Explanation:** briefly map each of the six refactoring requirements to the files and implementation.
4. **Code-smell review:** list the original code smells and explain how each was addressed.
5. **Execution instructions:** provide installation and test commands, required environment variables, and report/log locations.
6. **Validation:** check for syntax errors, missing imports, inconsistent locators, and mismatched expected messages. Do not claim tests were executed unless they were actually run.

## Constraints
- Do not change the application's intended login workflow or success condition.
- Do not remove the repository's core project requirements.
- Do not invent application behavior or selectors.
- Do not expose credentials in logs.
- Prefer simple, production-minded code over unnecessary frameworks.
- If a requested improvement conflicts with the existing repository, explain the trade-off before changing it.
