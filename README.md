# AI-Powered Test Automation with Playwright MCP, GitHub Copilot & PyCharm IDE

**Project:** AI-Powered Web UI Test Automation  
**Application Under Test:** [SauceDemo](https://www.saucedemo.com/)  
**Automation Framework:** Playwright with Python  
**Test Framework:** Pytest  
**AI Assistant:** GitHub Copilot  
**IDE:** PyCharm  
**MCP Integration:** Playwright MCP

---

## 1. Project Overview

This project demonstrates AI-powered web application test automation using **Playwright MCP, GitHub Copilot, Python, Pytest, and PyCharm IDE**.

The objective is to automate the login functionality of the SauceDemo web application using natural-language instructions and AI-assisted browser interaction.

Playwright MCP enables AI assistants to interact with the browser, locate web elements, enter data, perform actions, and validate application behavior.

GitHub Copilot assists in generating and improving the automation code, while PyCharm provides the development environment for maintaining and executing the test scripts.

The project follows a pytest-style structure and generates a reusable Python automation script.

## 2. Project Objectives

The main objectives are:

- Automate the SauceDemo login functionality.
- Use Playwright MCP tools to interact with the browser.
- Use GitHub Copilot to assist with automation script generation.
- Locate username and password fields using browser interaction.
- Enter valid login credentials.
- Verify that the username and password values are entered correctly.
- Click the Login button.
- Verify successful navigation to the SauceDemo home/inventory page.
- Generate and save the final automation script.
- Execute the saved test automatically in headed mode.
- Validate the complete login flow using Pytest assertions.

## 3. Application Under Test

**Website:** https://www.saucedemo.com/

SauceDemo is a sample e-commerce application designed for practicing web application testing and automation.

### Test Credentials

| Field | Test Data |
|---|---|
| Application URL | https://www.saucedemo.com/ |
| Username | standard_user |
| Password | secret_sauce |
| Login Button | Login |
| Expected Page | Products / Inventory |
| Expected Header | Swag Labs |

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Playwright | Browser automation |
| Playwright MCP | AI-driven browser interaction |
| Pytest | Test execution and assertions |
| GitHub Copilot | AI-assisted code generation |
| PyCharm | IDE for development |
| Chromium | Browser execution |
| Git & GitHub | Version control and project hosting |


## 5. Prerequisites

Before starting the project, ensure the following tools are installed:

1. Python 3.10 or above.
2. PyCharm IDE.
3. Node.js (required for the commonly used Playwright MCP server setup).
4. Git.
5. GitHub account.
6. GitHub Copilot access.
7. Playwright MCP server configured in your AI assistant.

Verify Python installation:

```bash
python --version
```

Verify Node.js installation:

```bash
node --version
```

Verify npm installation:

```bash
npm --version
```

## 6.Prompt
Open https://www.saucedemo.com/
Search for "Username"
Enter "standard_user"
Verify that the username is entered
Search for "Password"
Enter "secret_sauce"
Verify that Password is entered
Click on login 
Verify that the page opens with the label "Swag Labs"
Implementation Requirements:
Use pytest-style structure (functions starting with test_).
Execute each step interactively through Playwright MCP tools.
Once all steps succeed, generate and save the final test script as ai/search_user.py.
Run the saved test automatically in headed mode (browser visible).
If any step or assertion fails, identify and fix the issue, then rerun until the test passes.
Expected Output:
A fully working Playwright + pytest test script.
The script should automate the complete flow described above and successfully validate the username and Password in the results.
And click on login 
After clicking, verify the home page

## 7. Project Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
```

Navigate to the project directory:

```bash
cd AI-Powered-Playwright-Automation
```

### Step 2: Open the Project in PyCharm

1. Launch PyCharm.
2. Select Open Project.
3. Navigate to the cloned project folder.
4. Open the project.

### Step 3: Create a Virtual Environment

Open the PyCharm terminal and execute:

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

Create a `requirements.txt` file containing:

```text
pytest
playwright
pytest-playwright
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Step 5: Install Playwright Browsers

```bash
playwright install chromium
```

This downloads the Chromium browser required for Playwright execution.

## 8. Playwright MCP Configuration

Playwright MCP allows an AI assistant to interact with browser elements through structured browser automation tools.

### Configuration Steps

1. Open your AI assistant's MCP configuration.
2. Add the Playwright MCP server.
3. Configure the server using the appropriate MCP configuration format for your IDE or AI client.
4. Restart the AI assistant or reload its MCP connections.
5. Verify that the Playwright browser interaction tools are available.

Example Playwright MCP server configuration:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": [
        "@playwright/mcp@latest"
      ]
    }
  }
}
```

**Note:** The MCP server is used for AI-driven browser interactions during test development. The final Python test uses the Playwright Python library directly, so the MCP server does not need to be running during normal pytest execution.

## 9. Automation Workflow

The automation follows these steps:

**Step 1: Launch Browser**

Open SauceDemo using Playwright MCP.

**Step 2: Locate Username Field**

Search for the Username field and identify the corresponding input element.

**Step 3: Enter Username**

Enter:

```text
standard_user
```

Verify that the entered username matches the expected value.

**Step 4: Locate Password Field**

Search for the Password field.

**Step 5: Enter Password**

Enter:

```text
secret_sauce
```

Verify that the password field contains the expected value.

The password is masked in the browser UI, so the test validates its underlying input value rather than its displayed characters.

**Step 6: Click Login**

Locate and click the Login button.

**Step 7: Verify Successful Login**

After clicking Login, verify:

- The browser navigates to the inventory page.
- The page displays the expected application branding.
- The heading or logo contains the text `Swag Labs`.
- The Products heading is visible.

**Step 8: Generate Automation Script**

Once the interactive browser steps succeed, generate and save the final test script as:

```text
ai/search_user.py
```

**Step 9: Execute the Saved Test**

Run the generated test using pytest in headed mode.

## 10. Test Scenarios

| Test Case ID | Test Scenario | Expected Result |
|---|---|---|
| TC_001 | Open SauceDemo website | Login page loads successfully |
| TC_002 | Locate Username field | Username field is identified |
| TC_003 | Enter standard_user | Username is entered correctly |
| TC_004 | Verify Username | Username value matches expected data |
| TC_005 | Locate Password field | Password field is identified |
| TC_006 | Enter secret_sauce | Password is entered correctly |
| TC_007 | Verify Password | Password input value matches expected data |
| TC_008 | Click Login | Login action is successful |
| TC_009 | Verify application navigation | Inventory page opens |
| TC_010 | Verify Swag Labs branding | Swag Labs heading/logo is visible |
| TC_011 | Verify Products heading | Products heading is displayed |

## 11. Running the Automation Test

Navigate to the project root directory.

Execute the following command:

```bash
pytest ai/search_user.py -v -s --headed
```

**Command explanation:**

- `pytest`: Executes the test using Pytest.
- `ai/search_user.py`: Specifies the test file.
- `-v`: Displays detailed test execution information.
- `-s`: Displays print statements in the terminal.
- `--headed`: Runs the browser in visible mode.

If the test passes, Pytest should display:

```text
============================= test session starts =============================

collected 1 item

ai/search_user.py::test_saucedemo_login PASSED

============================== 1 passed ==============================
```

## 12. Expected Test Results

After successful execution, the following results should be observed:

| Validation | Expected Result |
|---|---|
| SauceDemo URL | Successfully opened |
| Username | standard_user |
| Password | secret_sauce |
| Username verification | Passed |
| Password verification | Passed |
| Login button | Clicked successfully |
| Navigation | Successful |
| Swag Labs heading | Visible |
| Products heading | Visible |
| Overall test status | PASSED |

## 13. Error Handling and Troubleshooting

### Issue 1: Playwright Browser Not Installed

**Error:**

```text
Executable doesn't exist
```

**Solution:**

```bash
playwright install chromium
```

### Issue 2: Pytest Command Not Recognized

**Solution:**

```bash
python -m pip install pytest
```

Run:

```bash
python -m pytest ai/search_user.py -v -s --headed
```

### Issue 3: Element Not Found

**Possible reasons:**

- Incorrect locator.
- Page has not finished loading.
- Element is not visible.
- Incorrect selector.

**Solution:**

Use Playwright's recommended locators and auto-waiting capabilities.

### Issue 4: Login Assertion Failed

Verify:

- Username is correct.
- Password is correct.
- Login button is enabled.
- The application has completed loading.
- The expected inventory page is displayed.

### Issue 5: Browser Does Not Open in Headed Mode

Ensure that the browser is not configured to run in headless mode.

Use:

```bash
pytest ai/search_user.py -v -s --headed
```

## 14. Key Learning Outcomes

Through this project, the following concepts can be demonstrated:

- AI-powered test automation.
- Playwright MCP integration.
- Natural-language browser interaction.
- GitHub Copilot-assisted test generation.
- Python-based browser automation.
- Pytest test structure and assertions.
- Element identification and interaction.
- Input field validation.
- Password field validation.
- End-to-end login testing.
- Browser execution in headed mode.
- Automation script generation and maintenance.

## 15. Future Enhancements

The project can be extended with additional automation scenarios:

1. Validate invalid login credentials.
2. Validate locked-out user login.
3. Verify error messages for empty fields.
4. Automate product listing validation.
5. Add product-to-cart functionality.
6. Validate shopping cart contents.
7. Automate checkout functionality.
8. Implement Page Object Model (POM).
9. Generate HTML execution reports.
10. Integrate automation tests with GitHub Actions CI/CD.
11. Add screenshot capture on test failure.
12. Implement data-driven testing using pytest parametrization.

## 16. Conclusion

This project demonstrates how AI-powered tools can simplify and accelerate the software testing process.

By combining Playwright MCP, GitHub Copilot, Python, Pytest, and PyCharm, testers can translate natural-language requirements into executable browser automation scripts.

The project automates the complete SauceDemo login workflow, validates the entered credentials, verifies successful navigation, and confirms that the application home/inventory page is displayed correctly.

It provides a foundation for building more advanced AI-assisted end-to-end automation frameworks.

---

**Project Status:** Initial Login Automation

**Application:** SauceDemo

**Automation:** Playwright + Python + Pytest

**AI Integration:** Playwright MCP + GitHub Copilot
