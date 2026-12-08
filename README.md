# AI-Powered Test Automation with Playwright MCP, GitHub Copilot & PyCharm IDE

## Project Overview

This project demonstrates AI-assisted end-to-end web application testing using **Playwright MCP, GitHub Copilot, Python, Pytest, and PyCharm IDE**.

The objective is to leverage AI-powered development assistance and browser automation to simplify test creation, execution, and validation.

The project follows the **Page Object Model (POM)** design pattern to maintain clean, reusable, scalable, and maintainable automation code.

## 🎥 Project Demo

Watch the complete demonstration of AI-Powered Test Automation using Playwright MCP, GitHub Copilot, and PyCharm IDE.

[▶️ Watch Project Demo](https://github.com/SanjanaVarma12/AI-Powered-Test-Automation-Framework/blob/main/Project.mp4)

## Tech Stack

- **Playwright MCP:** Interactive browser automation and UI validation.
- **GitHub Copilot:** AI-assisted test script generation and coding support.
- **PyCharm IDE:** Development environment for Python automation.
- **Python:** Programming language.
- **Pytest:** Test automation framework.
- **Playwright:** Browser automation library.
- **GitHub:** Source code management and project collaboration.

## Project Objectives

1. Explore AI-assisted test automation workflows.
2. Generate automation scripts with GitHub Copilot.
3. Interact with web applications using Playwright MCP.
4. Implement the Page Object Model design pattern.
5. Execute automated tests using Pytest.
6. Validate application behavior through UI assertions.
7. Execute tests in headed mode for visual verification.

**Application URL:** https://www.demoblaze.com/index.html

## 🎯 Test Scenario

The following end-to-end test scenario is automated:

### Login Functionality

1. Launch the DemoBlaze application.
2. Navigate to the homepage.
3. Click the **Log in** link in the top navigation bar.
4. Enter the username: `pavanol`.
5. Enter the password: `test@123`.
6. Click the **Log in** button.
7. Verify that the **Log out** link is visible.
8. Verify that the welcome message **Welcome pavanol** appears at the top-right corner.

### Logout Functionality

9. Click the **Log out** link.
10. Verify that the **Log in** link is visible again.
11. Confirm that the user has successfully logged out.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Pytest | Test execution and test management |
| Page Object Model (POM) | Framework design pattern |
| Playwright MCP | Interactive browser validation |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

The project follows a modular Page Object Model architecture.

```text
Playwright-Pytest-DemoBlaze/
│
├── ai/
│   ├── __init__.py
│   ├── pages/
│   │   ├── __init__.py
│   │   └── login_page.py
│   │
│   └── test_login_logout.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
└── .gitignore
```

### Folder and File Description

| File / Folder | Description |
|---|---|
| `ai/` | Contains automation test and page object files |
| `ai/pages/` | Stores page object classes |
| `login_page.py` | Contains login, logout, and page element interactions |
| `test_login_logout.py` | Contains the pytest test scenario and assertions |
| `conftest.py` | Manages browser and page fixtures |
| `pytest.ini` | Contains pytest configuration |
| `requirements.txt` | Lists project dependencies |
| `.gitignore` | Excludes unnecessary files from GitHub |

## 🏗️ Framework Design – Page Object Model (POM)

This project uses the Page Object Model design pattern to improve code reusability, maintainability, and readability.

### 1. Page Object Class

The `login_page.py` file manages the web elements and actions related to authentication.

Responsibilities include:

- Locating the Login navigation link.
- Entering username and password.
- Clicking the Login button.
- Verifying the Logout link.
- Verifying the welcome message.
- Clicking the Logout link.
- Verifying the Login link after logout.

### 2. Test Script

The `test_login_logout.py` file contains the actual test scenario.

Responsibilities include:

- Executing the login workflow.
- Validating successful authentication.
- Checking the welcome message.
- Executing the logout workflow.
- Validating successful logout.

### 3. Pytest Fixtures

The `conftest.py` file manages browser initialization and cleanup through reusable fixtures.

## ⚙️ Prerequisites

Before running the project, ensure the following are installed:

- Python 3.10 or higher
- pip
- Visual Studio Code or PyCharm
- Git
- Supported web browser (Chromium)

Verify Python installation:

```bash
python --version
```

Verify pip installation:

```bash
pip --version
```

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone (https://github.com/SanjanaVarma12/AI-Powered-Test-Automation-Framework)
```

Navigate to the project directory:

```bash
cd Playwright-Pytest-DemoBlaze
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS/Linux:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install Playwright Browsers

```bash
playwright install chromium
```

## ▶️ Running the Tests

### Run All Tests

```bash
pytest
```

### Run a Specific Test File

```bash
pytest ai/test_login_logout.py
```

### Run Tests in Headed Mode

To execute the test with a visible browser:

```bash
pytest ai/test_login_logout.py --headed
```

### Run Tests in Headed Mode with Slow Motion

```bash
pytest ai/test_login_logout.py --headed --slowmo 500
```

This introduces a delay between browser actions, making it easier to observe the automation execution.

### Run Tests with Verbose Output

```bash
pytest -v -s
```

## Prompt 
Generate and execute a Playwright test using pytest and Playwright MCP.
Test Scenario:
Open the URL: https://www.demoblaze.com/index.html
Click on the "Log in" link in the top navigation bar.
Enter pavanol in the Username field.
Enter test@123 in the Password field.
Click on the "Log in" button.
Verify that the "Log out" link is visible.
Verify that the text "Welcome pavanol" appears at the top right of the page.
Click on the "Log out" link.
Verify that the "Log in" link is visible again after logging out.
Implementation Requirements:
Apply the Page Object Model (POM) design pattern for page structure and element management.
Save all page object files inside the project's ai/ directory.
Follow the pytest-style convention (functions starting with test_).
Execute each step interactively using Playwright MCP tools to validate flow and elements.
Once all steps are validated successfully, generate and save the final test script as ai/test_login_logout.py.
Automatically execute the saved test in headed mode (browser visible)
If any step or assertion fails, analyze, fix, and rerun the test until it passes successfully.

## ✅ Expected Test Results

The test should validate the following checkpoints:

| Test Step | Expected Result |
|---|---|
| Open application | DemoBlaze homepage loads successfully |
| Click Login | Login modal appears |
| Enter username | Username is entered successfully |
| Enter password | Password is entered successfully |
| Click Login button | Authentication succeeds |
| Verify Logout link | Logout link is visible |
| Verify Welcome message | Welcome pavanol is displayed |
| Click Logout | User is logged out |
| Verify Login link | Login link becomes visible again |

**Expected outcome:** All assertions should pass successfully.

## Key Learning Outcomes

- AI-powered test case generation.
- Playwright MCP integration.
- GitHub Copilot-assisted automation development.
- Python and Pytest framework implementation.
- Page Object Model architecture.
- Browser-based functional testing.
- Automated UI assertions.
- Headed browser execution.
- GitHub project management.
  
## 🔍 Key Automation Concepts Demonstrated

This project demonstrates practical knowledge

## Author

**Sanjana Varma**

QA Engineer | Software Test Engineer | Automation Testing

**Focus Areas:** Manual Testing | Automation Testing | Playwright | Selenium | Python | Pytest | API Testing

---

⭐ This project is part of my continuous learning journey in AI-powered software testing and intelligent test automation.

