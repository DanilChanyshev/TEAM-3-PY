import allure
from playwright.sync_api import Playwright, sync_playwright, expect, Page
import pytest
from pages.users_read_all import ReadAllPage


def test_sorting_id(page: Page):

    sorting = ReadAllPage(page)
    all_id_asc, all_id_desc = sorting.sorting_id()

    with allure.step(f'Проверка сортировки ID по возрастанию ASC'):
        assert all_id_asc == sorted(all_id_asc), f"Список не отсортирован: {all_id_asc}"
    with allure.step(f'Проверка сортировки ID по убыванию DESC'):
        assert all_id_desc == sorted(all_id_desc, reverse=True), f"Список не отсортирован: {all_id_desc}"


def test_sorting_first_name(page: Page):

    sorting = ReadAllPage(page)
    valid_list_asc, valid_list_desc = sorting.sorting_first_name()

    with allure.step(f'Проверка сортировки First_Name ASC'):
        assert valid_list_asc == sorted(valid_list_asc), f"Список не отсортирован: {valid_list_asc}"
    with allure.step(f'Проверка сортировки First_Name ASC'):
        assert valid_list_desc == sorted(valid_list_desc, reverse=True), f"Список не отсортирован: {valid_list_desc}"
