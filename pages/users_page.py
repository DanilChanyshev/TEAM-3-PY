import re

import allure
from playwright.sync_api import expect

from pages.base_page import BasePage


class UsersPage(BasePage):

    LOAD_TIMEOUT_MS = 90_000

    TABLE_HEADERS = (
        "ID:",
        "First name:",
        "Last name:",
        "Age:",
        "Sex:",
        "Money:",
    )

    @allure.step("Проверить, что таблица пользователей загрузилась")
    def should_have_loaded_table(self):
        expect(self.page).to_have_url(re.compile(r"#/read/users$"))
        table = self.page.locator("table").first
        expect(table).to_be_visible(timeout=self.LOAD_TIMEOUT_MS)
        for header in self.TABLE_HEADERS:
            expect(table.get_by_role("columnheader", name=header)).to_be_visible(
                timeout=self.LOAD_TIMEOUT_MS
            )
        first_row = table.locator("tbody tr").first
        expect(first_row).to_be_visible(timeout=self.LOAD_TIMEOUT_MS)
        expect(first_row.locator("td").first).not_to_be_empty(timeout=self.LOAD_TIMEOUT_MS)
