# AI-Powered Test Automation Framework

## Project Overview
This project demonstrates AI-powered web test automation using Playwright MCP, GitHub Copilot, PyCharm IDE, Python and Pytest.

## Technologies Used
- Python
- Playwright
- Pytest
- Playwright MCP
- GitHub Copilot
- PyCharm IDE
- Page Object Model (POM)

## Test Application
https://www.demoblaze.com/index.html

## Test Scenarios
1. Navigate to the DemoBlaze website.
2. Click the Login link.
3. Enter valid username and password.
4. Verify successful login.
5. Verify the Logout link is visible.
6. Verify the welcome message.
7. Click Logout.
8. Verify successful logout.

## Framework Design
- Page Object Model (POM)
- Pytest test functions
- Reusable page elements and methods
- Browser automation using Playwright

## Project Structure
```text
AI-Playwright-Automation/
│
├── ai/
│   ├── pages.py
│   └── test_login_logout.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

```bash
pip install -r requirements.txt
playwright install
```

## Execute Tests

```bash
pytest ai/test_login_logout.py --headed
```
