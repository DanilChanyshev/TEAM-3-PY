import re
from playwright.sync_api import Playwright, sync_playwright, expect, Page
import pytest
from pages.base_page import BasePage


class ReadAllPage(BasePage):

    HEADER_USERS = '#basic-navbar-nav .dropdown:nth-child(1)'
    USERS_READ_ALL = ".dropdown-menu.show a:nth-child(1)"
    SORT_FIRST_NAME_BTN = ".btn-group button:nth-child(4)"
    SORT_ID_BTN = '.btn-group button:nth-child(3)'
    CELLS_ID = "tbody tr td:nth-child(1)"
    CELLS_FIRST_NAME = "tbody tr td:nth-child(2)"


    def open_all_users(self):
        self.page.goto("http://82.142.167.37:4881/")
        self.click(self.HEADER_USERS)
        self.click(self.USERS_READ_ALL)

    def sorting_id(self):
        #test_login(page)
        self.open_all_users()
        self.click(self.SORT_ID_BTN)
        all_id_asc = [int(x) for x in self.find(self.CELLS_ID).all_inner_texts()]
        self.click(self.SORT_ID_BTN)
        all_id_desc = [int(x) for x in self.find(self.CELLS_ID).all_inner_texts()]
        return all_id_asc, all_id_desc


    def sorting_first_name(self):
        self.open_all_users()
        self.click(self.SORT_FIRST_NAME_BTN)
        expect(self.find(self.SORT_FIRST_NAME_BTN)).to_contain_text("↑")
        actual_names_asc = self.find(self.CELLS_FIRST_NAME).all_inner_texts()
        actual_names_asc = [name.strip() for name in actual_names_asc]
        valid_list_asc = [name for name in actual_names_asc if re.fullmatch(r"^[а-яА-ЯёЁa-zA-Z]+$", name)]
        self.click(self.SORT_FIRST_NAME_BTN)
        expect(self.find(self.SORT_FIRST_NAME_BTN)).to_contain_text("↓")
        actual_names_desc = self.find(self.CELLS_FIRST_NAME).all_inner_texts()
        actual_names_desc = [name.strip() for name in actual_names_desc]
        valid_list_desc = [name for name in actual_names_desc if re.fullmatch(r"^[а-яА-ЯёЁa-zA-Z]+$", name)]
        return valid_list_asc, valid_list_desc