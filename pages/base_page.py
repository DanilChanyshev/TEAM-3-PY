from playwright.sync_api import Page, expect
from config.settings import settings

class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def open_page(self, path_segment: str):
        se = f"{settings.UI_BASE_URL}{path_segment}"
        self.page.goto(se)

    def check_title(self, title: str):
        expect(self.page).to_have_title(title)

    def find(self, locator: str):
        return self.page.locator(locator)

    def check_visible(self, locator: str):
        expect(self.page).to_have_visible(locator)