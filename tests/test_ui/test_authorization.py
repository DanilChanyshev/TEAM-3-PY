import re

import allure
import pytest

from config.settings import settings
from pages.authorization_page import AuthorizationPage
from pages.components.headers import DropdownItem, Headers, MenuBar

UNRELATED_COOKIE = "external_marker"
UNRELATED_COOKIE_VALUE = "keep-me"
PROTECTED_SCREENS = ("create/user", "read/userInfo")


@allure.epic("UI — Авторизация и доступ")
@allure.feature("Авторизация")
@allure.tag("ui", "authorization")
@pytest.mark.ui
class TestAuthorization:

    @allure.story("UI-01")
    @allure.title("UI-01. Успешная авторизация")
    def test_successful_authorization(self, page):
        authorization = AuthorizationPage(page)
        navigation = Headers(page)

        (authorization
            .open()
            .login(settings.UI_USER, settings.UI_PASSWORD)
            .should_have_jwt()
            .should_be_open())

        navigation.should_be_available()

        (navigation
            .open_menu_item(MenuBar.USERS, DropdownItem.READ_ALL)
            .should_have_loaded_table())

    @allure.story("UI-02")
    @allure.title("UI-02. Авторизация с невалидными данными")
    def test_authorization_with_invalid_data(self, page):
        authorization = AuthorizationPage(page)
        authorization.open()

        (authorization
            .fill_email(settings.UI_USER)
            .submit_and_accept_dialog(AuthorizationPage.VALIDATION_MESSAGE)
            .should_not_have_jwt()
            .should_be_open())

        (authorization
            .open()
            .fill_password(settings.UI_PASSWORD)
            .submit_and_accept_dialog(AuthorizationPage.VALIDATION_MESSAGE)
            .should_not_have_jwt()
            .should_be_open())

        (authorization
            .open()
            .login_with_invalid_credentials(settings.UI_USER, "wrong1")
            .should_not_have_jwt()
            .should_be_open())

        for path in PROTECTED_SCREENS:
            (authorization
                .open_page(f"/#/{path}")
                .should_be_open()
                .should_not_have_jwt()
                .check_url_not(re.compile(rf"#/{re.escape(path)}$")))

    @allure.story("UI-03")
    @allure.title("UI-03. Выход из приложения (LOGOUT)")
    def test_logout(self, page):
        authorization = AuthorizationPage(page)
        navigation = Headers(page)

        (authorization
            .open()
            .login(settings.UI_USER, settings.UI_PASSWORD)
            .should_have_jwt()
            .should_show_logout())

        (navigation
            .open_menu_item(MenuBar.USERS, DropdownItem.READ_ALL)
            .should_have_loaded_table())

        (navigation
            .open_menu_item(MenuBar.USERS, DropdownItem.CREATE_NEW)
            .should_be_opened())

        (navigation
            .open_menu_item(MenuBar.CARS, DropdownItem.READ_ALL)
            .should_be_opened())

        authorization = navigation.open_home()
        authorization.should_be_open().should_show_logout()

        (authorization
            .add_cookie(UNRELATED_COOKIE, UNRELATED_COOKIE_VALUE)
            .logout()
            .should_be_open()
            .should_not_have_jwt()
            .should_keep_cookie(UNRELATED_COOKIE, UNRELATED_COOKIE_VALUE))

        for path in PROTECTED_SCREENS:
            (authorization
                .open_page(f"/#/{path}")
                .should_be_open()
                .should_not_have_jwt()
                .should_keep_cookie(UNRELATED_COOKIE, UNRELATED_COOKIE_VALUE)
                .check_url_not(re.compile(rf"#/{re.escape(path)}$")))
