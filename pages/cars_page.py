import re

import allure
from playwright.sync_api import expect

from pages.base_page import BasePage


class CarsPage(BasePage):

    URL = re.compile(r"#/read/cars$")

    @allure.step("Проверить, что открыт экран Cars")
    def should_be_opened(self):
        expect(self.page).to_have_url(self.URL)
        return self
