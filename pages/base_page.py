from playwright.sync_api import Page, expect

from config.settings import settings


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def open_page(self, path_segment: str):
        self.page.goto(f"{settings.UI_BASE_URL}{path_segment}")

    def check_title(self, title: str):
        expect(self.page).to_have_title(title)

    def click(self, locator: str):
        self.page.locator(locator).click()

    def find(self, locator: str):
        return self.page.locator(locator)

    def check_visible(self, locator: str):
        expect(self.page).to_have_visible(locator)