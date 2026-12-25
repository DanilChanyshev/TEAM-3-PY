import allure
from playwright.sync_api import Playwright, sync_playwright, expect, Page
import pytest
from pages.users_read_all_page import ReadAllPage


class TestSort:

    @allure.story("UI-09")
    @allure.title("UI-09. Сортировка списка пользователей")
    @pytest.mark.parametrize("btn_number, cells_number", [
        (3, 1),
        (4, 2),
        (5, 3),
        (6, 4),
        (7, 5),
        (8, 6),
    ])
    def test_sorting(self,btn_number, cells_number, page: Page):

        sorting = ReadAllPage(page)

        attribute_list_asc = (sorting
                      .open_page('#/read/users')
                      .sort_btn(btn_number)
                      .wait_arrow_asc(btn_number)
                      .sorting(cells_number)
                      )

        attribute_list_desc = (sorting
                      .sort_btn(btn_number)
                      .wait_arrow_desc(btn_number)
                      .sorting(cells_number)
                      )

        with allure.step(f'Проверка сортировки атрибута по возрастанию ASC'):
            assert attribute_list_asc == sorted(attribute_list_asc), f"Список отсортирован неверно: {attribute_list_asc}"
        with allure.step(f'Проверка сортировки атрибута по убыванию DESC'):
            assert attribute_list_desc == sorted(attribute_list_desc, reverse=True), f"Список не отсортирован: {attribute_list_desc}"
