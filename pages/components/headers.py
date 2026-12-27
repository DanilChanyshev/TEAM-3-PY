import allure

from enum import Enum

import allure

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


class Headers(BasePage):

    BASIC_NAVBAR = "//div[@id = 'basic-navbar-nav']//a[text() = '{}']"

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

    @allure.step("раскрываем меню")
    def open_cars_dropdown(self):

        return self
        return self.find(self.BASIC_NAVBAR.format(MenuBar.HOUSES.value))

    @property
    def read_all_item(self):
        return self.page.get_by_role("link", name=DropdownItem.READ_ALL.value, exact=True)

    @property
    def create_new_item(self):
        return self.page.get_by_role("link", name=DropdownItem.CREATE_NEW.value, exact=True)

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
        }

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
