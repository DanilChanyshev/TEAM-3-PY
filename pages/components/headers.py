import re
from enum import Enum

import allure
from playwright.sync_api import expect

from pages.authorization_page import AuthorizationPage
from pages.base_page import BasePage
from pages.cars_page import CarsPage
from pages.create_user_page import CreateUserPage
from pages.users_page import UsersPage


class MenuBar(Enum):
    USERS = "Users"
    CARS = "Cars"
    HOUSES = "Houses"


class DropdownItem(Enum):
    READ_ALL = "Read all"
    CREATE_NEW = "Create new"
    READ_USER_WITH_CARS = "Read user with cars"
    ADD_MONEY = "Add money"
    BUY_SELL_CAR = "Buy or sell car"
    SETTLE_TO_HOUSE = "Settle to house"
    ISSUE_LOAN = "Issue a loan"
    READ_ONE_BY_ID = "Read one by ID"
    SETTLE_OR_EVICT = "Settle or evict user"



class Headers(BasePage):

    BASIC_NAVBAR = "//div[@id = 'basic-navbar-nav']//a[text() = '{}']"

    def _get_dropdown_items(self, parent_btn, item_text):
        """
        Находит элемент пункта меню внутри .dropdown-menu, который следует сразу за кнопкой.
        parent_btn: кнопка Users/Cars/Houses
        item_text: текст пункта (например, "Read all")
        """
        # Формируем XPath от страницы: ищем кнопку по тексту, затем её sibling div.dropdown-menu
        xpath_expr = (
            f"//a[normalize-space(text())='{parent_btn.text_content()}']"
            f"/following-sibling::div[contains(@class, 'dropdown-menu')]"
        )
        dropdown_menu = self.page.locator(f"xpath={xpath_expr}")

        # Внутри него ищем ссылку с нужным текстом
        return dropdown_menu.get_by_text(item_text, exact=True)

    @property
    def main_nav_bar(self):
        return self.find(".navbar-brand")

    @property
    def users_dropdown(self):
        return self.find(self.BASIC_NAVBAR.format(MenuBar.USERS.value))

    @property
    def cars_dropdown(self):
        return self.find(self.BASIC_NAVBAR.format(MenuBar.CARS.value))

    @property
    def houses_dropdown(self):
        return self.find(self.BASIC_NAVBAR.format("Houses"))

    @allure.step("Раскрыть выпадающее меню {menu_name}")
    def open_dropdown(self, menu_btn):
        menu_btn.click()
        # Ждём, что появится хотя бы один пункт (индикатор открытия)
        first_item = menu_btn.locator("xpath:following-sibling::div//a").first
        expect(first_item).to_be_visible(timeout=3000)
        return self

    @property
    def read_all_item(self):
        return self.page.get_by_role("link", name=DropdownItem.READ_ALL.value, exact=True)

    @property
    def create_new_item(self):
        return self.page.get_by_role("link", name=DropdownItem.CREATE_NEW.value, exact=True)

    @property
    def user_read_all(self):
        return self._get_dropdown_items(self.users_dropdown, DropdownItem.READ_ALL.value)

    @property
    def user_create_new(self):
        return self._get_dropdown_items(self.users_dropdown, DropdownItem.CREATE_NEW.value)

    @property
    def user_read_with_cars(self):
        return self._get_dropdown_items(self.users_dropdown, DropdownItem.READ_USER_WITH_CARS.value)

    @property
    def user_add_money(self):
        return self._get_dropdown_items(self.users_dropdown, DropdownItem.ADD_MONEY.value)

    @property
    def user_buy_sell_car(self):
        return self._get_dropdown_items(self.users_dropdown, DropdownItem.BUY_SELL_CAR.value)

    @property
    def user_settle_to_house(self):
        return self._get_dropdown_items(self.users_dropdown, DropdownItem.SETTLE_TO_HOUSE.value)

    @property
    def user_issue_loan(self):
        return self._get_dropdown_items(self.users_dropdown, DropdownItem.ISSUE_LOAN.value)

    @property
    def car_read_all(self):
        return self._get_dropdown_items(self.cars_dropdown, DropdownItem.READ_ALL.value)

    @property
    def car_create_new(self):
        return self._get_dropdown_items(self.cars_dropdown, DropdownItem.CREATE_NEW.value)

    @property
    def car_buy_sell(self):
        return self._get_dropdown_items(self.cars_dropdown, DropdownItem.BUY_SELL_CAR.value)

    @property
    def house_read_all(self):
        return self._get_dropdown_items(self.houses_dropdown, DropdownItem.READ_ALL.value)

    @property
    def house_read_one_by_id(self):
        return self._get_dropdown_items(self.houses_dropdown, DropdownItem.READ_ONE_BY_ID.value)

    @property
    def house_create_new(self):
        return self._get_dropdown_items(self.houses_dropdown, DropdownItem.CREATE_NEW.value)

    @property
    def house_settle_evict(self):
        return self._get_dropdown_items(self.houses_dropdown, DropdownItem.SETTLE_OR_EVICT.value)

    @property
    def link_all_post(self):
        return self.page.get_by_text("All POST")

    @property
    def link_all_delete(self):
        return self.page.get_by_text("All DELETE")

    @property
    def link_swagger_js(self):
        return self.page.get_by_text("Swagger-dev JS (Deprecated)")

    @property
    def link_swagger_mvc_dev(self):
        return self.page.get_by_text("Swagger-dev MVC")

    @property
    def link_swagger_mvc_master(self):
        return self.page.get_by_text("Swagger-master MVC")

    @property
    def menu_buttons(self):
        return {
            MenuBar.USERS: self.users_dropdown,
            MenuBar.CARS: self.cars_dropdown,
            MenuBar.HOUSES: self.houses_dropdown,
        }

    @property
    def menu_items(self):
        return {
            DropdownItem.READ_ALL: self.read_all_item,
            DropdownItem.CREATE_NEW: self.create_new_item,
            DropdownItem.READ_USER_WITH_CARS: self.user_read_with_cars,
            DropdownItem.ADD_MONEY: self.user_add_money,
            DropdownItem.BUY_SELL_CAR: self.user_buy_sell_car,
            DropdownItem.SETTLE_TO_HOUSE: self.user_settle_to_house,
            DropdownItem.ISSUE_LOAN: self.user_issue_loan,
            DropdownItem.READ_ONE_BY_ID: self.house_read_one_by_id,
            DropdownItem.SETTLE_OR_EVICT: self.house_settle_evict,
        }

    @property
    def users_menu_btn(self):
        return self.find(self.BASIC_NAVBAR.format(MenuBar.USERS.value))

    @property
    def cars_menu_btn(self):
        return self.find(self.BASIC_NAVBAR.format(MenuBar.CARS.value))

    @property
    def houses_menu_btn(self):
        return self.find(self.BASIC_NAVBAR.format(MenuBar.HOUSES.value))

    @property
    def users_dropdown_container(self):
        return self.page.locator(
            "xpath=//a[normalize-space(text())='Users']/following-sibling::div[contains(@class, 'dropdown-menu')]"
        )

    @property
    def cars_dropdown_container(self):
        return self.page.locator(
            "xpath=//a[normalize-space(text())='Cars']/following-sibling::div[contains(@class, 'dropdown-menu')]"
        )

    @property
    def houses_dropdown_container(self):
        return self.page.locator(
            "xpath=//a[normalize-space(text())='Houses']/following-sibling::div[contains(@class, 'dropdown-menu')]"
        )

    @allure.step("раскрываем меню")
    def open_cars_dropdown(self):
        # return self
        return self.find(self.BASIC_NAVBAR.format(MenuBar.HOUSES.value))

    @allure.step("Проверить доступность навигационного меню")
    def should_be_available(self):
        self.check_visible(self.main_nav_bar)
        self.check_visible(self.users_dropdown)
        self.check_visible(self.cars_dropdown)
        self.check_visible(self.houses_dropdown)
        return self

    @allure.step("Открыть {menu} → {item}")
    def open_menu_item(self, menu: MenuBar, item: DropdownItem):
        self.menu_buttons[menu].click()
        self.menu_items[item].click()
        if (menu, item) == (MenuBar.USERS, DropdownItem.READ_ALL):
            return UsersPage(self.page)
        if (menu, item) == (MenuBar.CARS, DropdownItem.READ_ALL):
            return CarsPage(self.page)
        if (menu, item) == (MenuBar.USERS, DropdownItem.CREATE_NEW):
            return CreateUserPage(self.page)
        return self

    @allure.step("Вернуться на экран Authorization")
    def open_home(self):
        # Клик по логотипу меняет URL на «/#», но оставляет предыдущий экран,
        # поэтому корневой URL открываем явно.
        self.open_page("/")
        return AuthorizationPage(self.page)

    @allure.step("Проверить отображение бренда PFLB Test-API")
    def should_display_brand(self):
        brand_element = self.main_nav_bar
        self.check_visible(brand_element)
        expect(brand_element).to_have_text("PFLB Test-API", timeout=5000)
        return self

    @allure.step("Раскрыть выпадающее меню {menu_name}")
    def open_dropdown(self, menu_btn, menu_name: str):
        menu_btn.click()

        # Формируем XPath от страницы (так Playwright правильно его парсит)
        # Ищем кнопку по тексту, затем её sibling div.dropdown-menu
        xpath_expr = (
            f"//a[normalize-space(text())='{menu_name}']"
            f"/following-sibling::div[contains(@class, 'dropdown-menu')]"
        )
        dropdown_container = self.page.locator(f"xpath={xpath_expr}")

        # Ждём, пока появится хотя бы одна ссылка внутри меню
        expect(dropdown_container.locator("a").first).to_be_visible(timeout=5000)
        return self

    def close_dropdown(self):
        """
        Закрывает выпадающее меню кликом по body и проверяет, что оно действительно скрылось.
        """
        # Кликаем вне меню, чтобы закрыть его
        self.page.click("body")

        # Проверяем, что контейнеры всех выпадающих меню не видны
        expect(self.users_dropdown_container).not_to_be_visible(timeout=2000)
        expect(self.cars_dropdown_container).not_to_be_visible(timeout=2000)
        expect(self.houses_dropdown_container).not_to_be_visible(timeout=2000)

        return self

    @allure.step("Проверить href ссылки на '{expected_href}'")
    def check_href(self, locator, expected_href: str):
        """
        Проверяет, что у переданного локатора атрибут href равен ожидаемому значению.
        """
        pattern = re.compile(re.escape(expected_href))
        expect(locator).to_have_attribute("href", pattern)
        return self

    @allure.step("Проверить место открытия ссылки после клика (новая/текущая вкладка)")
    def check_tab_after_click(self, locator, should_open_in_new_tab: bool, link_name: str = "Unknown"):
        if should_open_in_new_tab:
            with self.page.expect_popup() as popup_info:
                locator.click()
            new_page = popup_info.value
            new_page.close()  # Сразу закрываем, чтобы не плодить вкладки
        else:
            initial_url = self.page.url
            initial_pages_count = len(self.page.context.pages)

            locator.click()

            current_url = self.page.url
            current_pages_count = len(self.page.context.pages)

            # Если количество страниц выросло — значит, открылась новая вкладка (это ошибка для False)
            if current_pages_count > initial_pages_count:
                # Закрываем лишние вкладки
                for page in self.page.context.pages:
                    if page != self.page:
                        page.close()
                raise AssertionError(
                    f"Ссылка '{link_name}' открылась в новой вкладке, хотя должна была остаться в текущей. "
                    f"Локатор: {locator}"
                )

            # Проверяем, что навигация сработала
            if current_url == initial_url:
                raise AssertionError(
                    f"URL не изменился после клика для ссылки '{link_name}'. "
                    f"Было: {initial_url}, стало: {current_url}. Локатор: {locator}"
                )
        return self

    @allure.step("Проверить наличие основных меню: Users, Cars, Houses")
    def should_have_main_menus(self):
        """
        Проверяет, что кнопки главного меню (Users, Cars, Houses) видны на странице.
        """
        self.check_visible(self.users_dropdown)
        self.check_visible(self.cars_dropdown)
        self.check_visible(self.houses_dropdown)
        return self



