import re
import allure
from playwright.sync_api import expect
from pages.base_page import BasePage


class CreateUserPage(BasePage):

    URL = re.compile(r"#/create/user$")

    @property
    def push_to_api(self):
        self.page.get_by_text("PUSH TO API").click()
        return self


    @allure.step("Проверить, что открыт экран создания пользователя")
    def should_be_opened(self):
        expect(self.page).to_have_url(self.URL)
       #self.check_visible(self.push_to_api) #Предлагаю убрать, т.к проверки итак есть на поиске элементов, и нам эта кнопка нужна на клик
        return self


    @allure.step(f'Нахождение поля в создании пользователя') #
    def create_user_field(self, cells_number):
        return self.find(f'tbody tr td:nth-child({cells_number}) input')


    @allure.step("")
    @allure.step(f"Ввести Атрибут ")
    def fill_attribute(self,cells_number, attribute):
        self.create_user_field(cells_number).fill(attribute)
        return self


    def radio_button(self, sex):
        self.find(f'[value={sex}]').click()
        return self


    def get_status(self):
        status_locator = self.find('.status.btn.btn-secondary')
        expect(status_locator).not_to_have_text("Status: not pushed")
        return status_locator.inner_text().strip()


    def get_id(self):
        new_user = self.find('.newId')
        expect(new_user).not_to_be_empty()
        return new_user.inner_text().strip()


