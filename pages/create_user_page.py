import re

import allure
from playwright.sync_api import expect

from pages.base_page import BasePage


class CreateUserPage(BasePage):

    URL = re.compile(r"#/create/user$")

    @property
    def push_to_api(self):
        return self.page.get_by_text("PUSH TO API")

    @allure.step("Проверить, что открыт экран создания пользователя")
    def should_be_opened(self):
        expect(self.page).to_have_url(self.URL)
        self.check_visible(self.push_to_api)
        return self
