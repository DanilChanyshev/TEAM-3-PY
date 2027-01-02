import re
import allure
import pytest
from config.settings import settings
from pages.authorization_page import AuthorizationPage
from pages.components.headers import Headers, MenuBar, DropdownItem
from pages.create_user_page import CreateUserPage



class TestCreateUsers:

    @allure.story("UI-09")
    @allure.title("UI-09. Создание пользователей")
    def test_create_user_positive(self, page):

        success_text = 'Status: Successfully pushed, code: 201'
        new_user_text = 'New user ID:'
        authorization = AuthorizationPage(page)
        navigation = Headers(page)
        creating = CreateUserPage(page)

        (authorization
         .open()
         .login(settings.UI_USER, settings.UI_PASSWORD)
         .should_show_logout())

        (navigation
         .open_menu_item(MenuBar.USERS, DropdownItem.CREATE_NEW)
         .should_be_opened())

        (creating
         .fill_attribute(2, 'First_Test')
         .fill_attribute(3, 'Test')
         .fill_attribute(4, '20')
         .radio_button('MALE')
         .fill_attribute(6, '2000')
         .push_to_api)

        status = creating.get_status()
        user = creating.get_id()

        with allure.step('Сличение текста ошибки'):
            assert status == success_text, f'Ошибка: {status} =! {success_text}'
            assert re.fullmatch(r"New user ID:\s*\d+", user), f'Неверный формат ID: "{user}"'



    @pytest.mark.parametrize("first_name, last_name, age, sex, money", [
        ('', 'Last_name', '12', 'MALE', '2000'),
        ('First_name', '', '12', 'MALE', '2000'),
        ('', 'Last_name', '', 'MALE', '2000'),
        ('', 'Last_name', '12', 'MALE', '')
    ])
    def test_create_user_negatives(self, page, first_name, last_name, age, sex, money):

        error_400 = 'Status: AxiosError: Request failed with status code 400'
        invalid_data = 'Status: Invalid request data'
        errors = [error_400, invalid_data]

        authorization = AuthorizationPage(page)
        navigation = Headers(page)
        creating = CreateUserPage(page)

        (authorization
         .open()
         .login(settings.UI_USER, settings.UI_PASSWORD)
         .should_show_logout())

        (navigation
         .open_menu_item(MenuBar.USERS, DropdownItem.CREATE_NEW)
         .should_be_opened())


        #СДЕЛАТЬ ОТДЕЛЬНУЮ ПРОВЕРКУ БЕЗ КНОПКИ SEX

        status = (creating
         .fill_attribute(2, first_name)
         .fill_attribute(3, last_name)
         .fill_attribute(4, age)
         .radio_button(sex)
         .fill_attribute(6, money)
         .push_to_api
         .get_status()
                  )

        with allure.step('Сличение текста ошибки'):
            assert status in errors, f'Ошибка {status} отсутствует в массиве {errors}'

