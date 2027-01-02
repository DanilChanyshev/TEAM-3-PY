from playwright.sync_api import Page, expect, Locator

from config.settings import settings


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def open_page(self, path_segment: str):
        self.page.goto(f"{settings.UI_BASE_URL}{path_segment}")
        return self

    def check_title(self, title: str):
        expect(self.page).to_have_title(title)
        return self

    def find(self, locator: str) -> Locator:
        return self.page.locator(locator)

    def check_visible(self, locator: Locator):
        expect(locator).to_be_visible()
        return self

    def check_contain_text(self, text: str, locator: Locator):
        expect(locator).to_contain_text(text)

    def check_url(self, url):
        expect(self.page).to_have_url(url)
        return self

    def check_url_not(self, url):
        expect(self.page).not_to_have_url(url)
        return self
