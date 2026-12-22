import re

import allure
from playwright.sync_api import Dialog, expect

from config.settings import settings
from pages.base_page import BasePage


class AuthorizationPage(BasePage):

    SUCCESS_MESSAGE = "Successful authorization"
    VALIDATION_MESSAGE = "Incorrect input data"
    REQUEST_ERROR_MESSAGE = "Bad request"

    def __init__(self, page):
        super().__init__(page)
        self.email_input = page.get_by_placeholder("Enter your email...")
        self.password_input = page.get_by_placeholder("Enter your password...")
        self.go_button = page.get_by_role("button", name="GO", exact=True)
        self.logout_button = page.get_by_role("button", name="LOGOUT", exact=True)

    @allure.step("Открыть страницу авторизации")
    def open(self):
        self.open_page("/")
        self.should_be_open()

    @allure.step("Проверить, что открыта форма Authorization")
    def should_be_open(self):
        expect(self.page).to_have_title("PFLB Test-API")
        expect(self.page.locator(".card-title").filter(has_text="Authorization")).to_be_visible()
        expect(self.email_input).to_be_visible()
        expect(self.password_input).to_be_visible()
        expect(self.go_button).to_be_visible()

    @allure.step("Ввести email {email}")
    def fill_email(self, email: str):
        self.email_input.fill(email)

    @allure.step("Ввести пароль")
    def fill_password(self, password: str):
        self.password_input.fill(password)

    @allure.step("Оставить поле пароля пустым")
    def leave_password_empty(self):
        self.password_input.click()
        self.email_input.click()

    @allure.step("Оставить поле email пустым")
    def leave_email_empty(self):
        self.email_input.click()
        self.password_input.click()

    @allure.step("Нажать GO")
    def submit(self):
        self.go_button.click()

    @allure.step("Нажать GO и дождаться сообщения «{expected_message}»")
    def submit_and_accept_dialog(self, expected_message: str) -> str:
        messages: list[str] = []

        def accept_dialog(dialog: Dialog):
            messages.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", accept_dialog)
        self.go_button.click()
        assert messages == [expected_message]
        return messages[0]

    @allure.step("Авторизоваться валидными данными")
    def login(self, email: str, password: str):
        self.fill_email(email)
        self.fill_password(password)
        with self.page.expect_response(self._is_login_response) as response_info:
            with self.page.expect_event("dialog") as dialog_info:
                self.go_button.click()
        dialog = dialog_info.value
        assert dialog.message == self.SUCCESS_MESSAGE
        response = response_info.value
        with self.page.expect_event("load"):
            dialog.accept()
        return response

    @allure.step("Отправить неверные учётные данные")
    def login_with_invalid_credentials(self, email: str, password: str):
        self.fill_email(email)
        self.fill_password(password)
        with self.page.expect_response(self._is_login_response) as response_info:
            with self.page.expect_event("dialog") as dialog_info:
                self.go_button.click()
        dialog = dialog_info.value
        dialog.accept()
        return response_info.value, dialog

    @allure.step("Проверить сообщение об ошибке «{message}»")
    def should_show_error(self, message: str):
        expect(self.page.get_by_text(message)).to_be_visible()

    @allure.step("Проверить, что кнопка LOGOUT отображается")
    def should_show_logout(self):
        expect(self.logout_button).to_be_visible()

    @allure.step("Нажать LOGOUT")
    def logout(self):
        with self.page.expect_event("load"):
            self.logout_button.click()

    @allure.step("Проверить, что cookie jwt отсутствует")
    def should_not_have_jwt(self):
        assert self.cookie("jwt") is None
        assert "jwt=" not in self.page.evaluate("document.cookie")

    @allure.step("Проверить, что cookie jwt создана")
    def should_have_jwt(self, token: str | None = None):
        jwt = self.cookie("jwt")
        assert jwt is not None
        assert jwt["value"]
        if token is not None:
            assert jwt["value"] == token
        return jwt

    @allure.step("Добавить постороннюю cookie домена")
    def add_unrelated_cookie(self, name: str, value: str):
        self.page.context.add_cookies(
            [
                {
                    "name": name,
                    "value": value,
                    "url": f"{settings.UI_BASE_URL}/",
                    # Logout приложения удаляет все cookie, доступные из
                    # document.cookie. HttpOnly-cookie он тронуть не должен.
                    "httpOnly": True,
                }
            ]
        )

    @allure.step("Проверить, что посторонняя cookie {name} сохранилась")
    def should_keep_cookie(self, name: str, value: str):
        cookie = self.cookie(name)
        assert cookie is not None
        assert cookie["value"] == value
        assert cookie["httpOnly"] is True

    @allure.step("Открыть защищённый экран {path}")
    def open_protected_screen(self, path: str):
        self.page.goto(f"{settings.UI_BASE_URL}/#/{path.lstrip('/')}")

    @allure.step("Проверить, что защищённый экран {path} недоступен")
    def should_deny_protected_screen(self, path: str):
        self.open_protected_screen(path)
        self.should_be_open()
        expect(self.page).not_to_have_url(re.compile(rf"#/{re.escape(path)}$"))

    def cookie(self, name: str):
        matches = [item for item in self.page.context.cookies() if item["name"] == name]
        return matches[0] if matches else None

    @staticmethod
    def _is_login_response(response) -> bool:
        return response.request.method == "POST" and response.url.endswith("/login")
