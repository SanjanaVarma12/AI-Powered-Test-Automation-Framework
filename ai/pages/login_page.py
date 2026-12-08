from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.username_field = page.locator("#loginusername")
        self.password_field = page.locator("#loginpassword")
        self.submit_button = page.get_by_role("button", name="Log in", exact=True)

    def login(self, username: str, password: str) -> None:
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.submit_button.click()
