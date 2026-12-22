import allure
from playwright.sync_api import expect

from pages.base_page import BasePage


class Headers(BasePage):

    BASIC_NAVBAR = "//div[@id = 'basic-navbar-nav']//a[text() = '{}']"

    @property
    def main_nav_bar(self):
        return self.find(".navbar-brand")

    @property
    def users_dropdown(self):
        return self.find(self.BASIC_NAVBAR.format("Users"))

    @property
    def cars_dropdown(self):
        return self.find(self.BASIC_NAVBAR.format("Cars"))

    @property
    def houses_dropdown(self):
        return self.find(self.BASIC_NAVBAR.format("Houses"))

    @allure.step("Проверить доступность навигационного меню")
    def should_be_available(self):
        expect(self.main_nav_bar).to_be_visible()
        expect(self.users_dropdown).to_be_visible()
        expect(self.cars_dropdown).to_be_visible()
        expect(self.houses_dropdown).to_be_visible()

    @allure.step("Открыть {menu} → {item}")
    def open_menu_item(self, menu: str, item: str):
        self.page.get_by_role("button", name=menu, exact=True).click()
        self.page.get_by_role("link", name=item, exact=True).click()

    @allure.step("Вернуться на экран Authorization")
    def open_home(self):
        self.open_page("/")
