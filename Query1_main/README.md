# Query1 – Refactored Selenium Login Automation

This project retains the original Selenium + Pytest login automation purpose and its configurable target URL/credentials, Chrome headless execution, shared browser fixture, and self-contained HTML report. The code is reorganized around Page Object Model (POM), centralized locators, reusable login actions, explicit waits, and logging.

## Project structure

```text
Query1_refactored/
├── config/
│   ├── locators.py
│   └── settings.py
├── pages/
│   └── login_page.py
├── tests/
│   └── test_login.py
├── logs/                 # Created automatically
├── reports/              # Created automatically by pytest-html
├── conftest.py
├── pytest.ini
├── requirements.txt
├── Prompt.md
└── README.md
```

## Setup

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python -m pytest
```

Selenium Manager (included with modern Selenium) manages the ChromeDriver installation. Chrome/Chromium must be installed.

## Configuration

Defaults preserve the original demo credentials and target. Override them with environment variables rather than editing test code.

PowerShell:
```powershell
$env:BASE_URL = "https://the-internet.herokuapp.com"
$env:VALID_USERNAME = "tomsmith"
$env:VALID_PASSWORD = "SuperSecretPassword!"
$env:INVALID_PASSWORD = "wrong-password"
$env:HEADLESS = "true"
python -m pytest
```

Bash:
```bash
export BASE_URL="https://the-internet.herokuapp.com"
export VALID_USERNAME="tomsmith"
export VALID_PASSWORD="SuperSecretPassword!"
export INVALID_PASSWORD="wrong-password"
export HEADLESS="true"
python -m pytest
```

## Deliverables and design choices

- `pages/login_page.py`: Page Object and reusable `login(username, password)` method.
- `config/locators.py`: all login-page locators in one place.
- `config/settings.py`: environment-driven configuration.
- `conftest.py`: browser lifecycle and logging fixture.
- `tests/test_login.py`: positive and negative login tests.
- `reports/report.html`: generated self-contained test report.
- `logs/automation.log`: execution log.

The demo site credentials are public test credentials, not production secrets. For real applications, inject secrets through a secure CI secret store. Do not commit passwords or generated logs/reports.
