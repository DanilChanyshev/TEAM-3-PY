import allure
import pytest

from config.settings import settings
from pages.authorization_page import AuthorizationPage
from pages.components.headers import Headers
from pages.users_page import UsersPage

UNRELATED_COOKIE = "external_marker"
UNRELATED_COOKIE_VALUE = "keep-me"
PROTECTED_SCREENS = ("create/user", "read/userInfo")


@allure.feature("UI — Авторизация и доступ")
@pytest.mark.ui
class TestAuthorization:

    @allure.story("UI-01")
    @allure.title("UI-01. Успешная авторизация")
    def test_successful_authorization(self, page):
        authorization = AuthorizationPage(page)
        navigation = Headers(page)
        users = UsersPage(page)

        authorization.open()

        response = authorization.login(settings.UI_USER, settings.UI_PASSWORD)

        with allure.step("Проверить успешный ответ авторизации и сообщение об успехе"):
            assert response.status == 202
            # После подтверждения dialog приложение перезагружает страницу,
            # поэтому тело ответа уже недоступно. Токен берём из cookie,
            # которую приложение устанавливает из access_token ответа.
            token = authorization.should_have_jwt()["value"]
            assert token

        authorization.should_have_jwt(token)
        authorization.should_be_open()
        navigation.should_be_available()

        navigation.open_menu_item("Users", "Read all")
        users.should_have_loaded_table()

    @allure.story("UI-02")
    @allure.title("UI-02. Авторизация с невалидными данными")
    def test_authorization_with_invalid_data(self, page):
        authorization = AuthorizationPage(page)
        authorization.open()

        with allure.step("Отправить форму без пароля"):
            authorization.fill_email(settings.UI_USER)
            authorization.leave_password_empty()
            authorization.should_show_error("password cannot be empty")
            authorization.submit_and_accept_dialog(AuthorizationPage.VALIDATION_MESSAGE)
            authorization.should_not_have_jwt()
            authorization.should_be_open()

        with allure.step("Отправить форму без логина"):
            authorization.open()
            authorization.fill_password(settings.UI_PASSWORD)
            authorization.leave_email_empty()
            authorization.should_show_error("email cannot be empty")
            authorization.submit_and_accept_dialog(AuthorizationPage.VALIDATION_MESSAGE)
            authorization.should_not_have_jwt()
            authorization.should_be_open()

        with allure.step("Отправить несуществующие или неверные учётные данные"):
            authorization.open()
            response, dialog = authorization.login_with_invalid_credentials(
                settings.UI_USER,
                "wrong1",
            )
            assert dialog.message == AuthorizationPage.REQUEST_ERROR_MESSAGE
            assert response.status == 403
            authorization.should_not_have_jwt()
            authorization.should_be_open()

        with allure.step("Проверить, что защищённые экраны недоступны"):
            for path in PROTECTED_SCREENS:
                authorization.should_deny_protected_screen(path)
                authorization.should_not_have_jwt()

    @allure.story("UI-03")
    @allure.title("UI-03. Выход из приложения (LOGOUT)")
    def test_logout(self, page):
        authorization = AuthorizationPage(page)
        navigation = Headers(page)
        users = UsersPage(page)

        authorization.open()
        response = authorization.login(settings.UI_USER, settings.UI_PASSWORD)
        assert response.status == 202
        authorization.should_have_jwt()
        authorization.should_show_logout()

        navigation.open_menu_item("Users", "Read all")
        users.should_have_loaded_table()

        navigation.open_menu_item("Users", "Create new")
        page.wait_for_url("**#/create/user")
        authorization.page.get_by_text("PUSH TO API").wait_for()

        navigation.open_menu_item("Cars", "Read all")
        page.wait_for_url("**#/read/cars")

        navigation.open_home()
        authorization.should_be_open()
        authorization.should_show_logout()

        authorization.add_unrelated_cookie(UNRELATED_COOKIE, UNRELATED_COOKIE_VALUE)
        authorization.logout()

        with allure.step("Проверить очистку cookie авторизации и возврат к форме Authorization"):
            authorization.should_be_open()
            authorization.should_not_have_jwt()

        authorization.should_keep_cookie(UNRELATED_COOKIE, UNRELATED_COOKIE_VALUE)

        with allure.step("Проверить, что после выхода защищённые экраны недоступны"):
            for path in PROTECTED_SCREENS:
                authorization.should_deny_protected_screen(path)
                authorization.should_not_have_jwt()
                authorization.should_keep_cookie(UNRELATED_COOKIE, UNRELATED_COOKIE_VALUE)
