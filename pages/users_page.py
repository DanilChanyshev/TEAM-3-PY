import re

import allure
from playwright.sync_api import expect

from pages.base_page import BasePage


class UsersPage(BasePage):

    USERS_URL = re.compile(r"#/read/users$")
    CREATE_USER_URL = re.compile(r"#/create/user$")
    TABLE_HEADERS = (
        "ID:",
        "First name:",
        "Last name:",
        "Age:",
        "Sex:",
        "Money:",
    )

    @property
    def table(self):
        return self.find("table").first

    @property
    def first_row(self):
        return self.table.locator("tbody tr").first

    @property
    def first_row_first_cell(self):
        return self.first_row.locator("td").first

    @property
    def push_to_api(self):
        return self.page.get_by_text("PUSH TO API")

    @allure.step("Открыть экран {path}")
    def open_screen(self, path: str):
        self.open_page(f"/#/{path.lstrip('/')}")

    @allure.step("Проверить, что таблица пользователей загрузилась")
    def should_have_loaded_table(self):
        expect(self.page).to_have_url(self.USERS_URL)
        self.check_visible(self.table)
        for header in self.TABLE_HEADERS:
            self.check_visible(self.table.get_by_role("columnheader", name=header))
        self.check_visible(self.first_row)
        expect(self.first_row_first_cell).not_to_be_empty()

    @allure.step("Проверить, что открыт экран создания пользователя")
    def should_be_create_user_page(self):
        expect(self.page).to_have_url(self.CREATE_USER_URL)
        self.check_visible(self.push_to_api)
