import allure

from pages.base_page import BasePage


class Headers(BasePage):

    BASIC_NAVBAR = "//div[@id = 'basic-navbar-nav']//a[text() = '%s']"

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

    @allure.step("раскрываем меню")
    def open_cars_dropdown(self):

        return self