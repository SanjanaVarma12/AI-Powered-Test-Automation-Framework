from playwright.sync_api import expect, sync_playwright

from ai.pages.home_page import HomePage
from ai.pages.login_page import LoginPage


def test_login_logout() -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            home_page = HomePage(page)
            home_page.open()
            home_page.open_login_dialog()

            login_page = LoginPage(page)
            expect(login_page.username_field).to_be_visible()
            expect(login_page.password_field).to_be_visible()
            login_page.login("pavanol", "test@123")

            expect(home_page.logout_link).to_be_visible(timeout=15000)
            expect(home_page.welcome_message).to_be_visible()

            home_page.logout()
            expect(home_page.login_link).to_be_visible(timeout=10000)
        finally:
            browser.close()
