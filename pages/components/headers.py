import allure

from pages.base_page import BasePage


class Headers(BasePage):

    BASIC_NAVBAR = "//div[@id = 'basic-navbar-nav']//a[text() = '{}']"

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

    @property
    def read_all_item(self):
        return self.page.get_by_role("link", name="Read all", exact=True)

    @property
    def create_new_item(self):
        return self.page.get_by_role("link", name="Create new", exact=True)

    @property
    def menu_buttons(self):
        return {
            "Users": self.users_dropdown,
            "Cars": self.cars_dropdown,
            "Houses": self.houses_dropdown,
        }

    @property
    def menu_items(self):
        return {
            "Read all": self.read_all_item,
            "Create new": self.create_new_item,
        }

    @allure.step("Проверить доступность навигационного меню")
    def should_be_available(self):
        self.check_visible(self.main_nav_bar)
        self.check_visible(self.users_dropdown)
        self.check_visible(self.cars_dropdown)
        self.check_visible(self.houses_dropdown)

    @allure.step("Открыть {menu} → {item}")
    def open_menu_item(self, menu: str, item: str):
        self.menu_buttons[menu].click()
        self.menu_items[item].click()

    @allure.step("Вернуться на экран Authorization")
    def open_home(self):
        # Клик по логотипу меняет URL на «/#», но оставляет предыдущий экран,
        # поэтому корневой URL открываем явно.
        self.open_page("/")
