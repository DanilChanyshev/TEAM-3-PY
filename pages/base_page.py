from playwright.sync_api import Page, expect, Locator

from config.settings import settings


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def open_page(self, path_segment: str):
        self.page.goto(f"{settings.UI_BASE_URL}{path_segment}")

    def check_title(self, title: str):
        expect(self.page).to_have_title(title)

    def find(self, locator: str) -> Locator:
        return self.page.locator(locator)

    def check_visible(self, locator: Locator):
        expect(locator).to_be_visible()
