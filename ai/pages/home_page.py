from playwright.sync_api import Page


class HomePage:
    URL = "https://www.demoblaze.com/index.html"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.login_link = page.get_by_role("link", name="Log in", exact=True)
        self.logout_link = page.get_by_role("link", name="Log out", exact=True)
        self.welcome_message = page.get_by_text("Welcome pavanol", exact=True)

    def open(self) -> None:
        self.page.goto(self.URL, wait_until="domcontentloaded")

    def open_login_dialog(self) -> None:
        self.login_link.click()

    def logout(self) -> None:
        self.logout_link.click()
