import allure
from playwright.sync_api import Dialog

from config.settings import settings
from pages.base_page import BasePage


class AuthorizationPage(BasePage):

    SUCCESS_MESSAGE = "Successful authorization"
    VALIDATION_MESSAGE = "Incorrect input data"
    REQUEST_ERROR_MESSAGE = "Bad request"
    TITLE = "PFLB Test-API"
    LOGIN_RESPONSE_URL = "**/login"

    @property
    def email_input(self):
        return self.page.get_by_placeholder("Enter your email...")

    @property
    def password_input(self):
        return self.page.get_by_placeholder("Enter your password...")

    @property
    def go_button(self):
        return self.page.get_by_role("button", name="GO", exact=True)

    @property
    def logout_button(self):
        return self.page.get_by_role("button", name="LOGOUT", exact=True)

    @property
    def title(self):
        return self.find(".card-title").filter(has_text="Authorization")

    @allure.step("Открыть страницу авторизации")
    def open(self):
        self.open_page("/")
        self.should_be_open()

    @allure.step("Проверить, что открыта форма Authorization")
    def should_be_open(self):
        self.check_title(self.TITLE)
        self.check_visible(self.title)
        self.check_visible(self.email_input)
        self.check_visible(self.password_input)
        self.check_visible(self.go_button)

    @allure.step("Ввести email {email}")
    def fill_email(self, email: str):
        self.email_input.fill(email)

    @allure.step("Ввести пароль")
    def fill_password(self, password: str):
        self.password_input.fill(password)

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

    @allure.step("Ввести учётные данные и нажать GO")
    def submit_credentials(self, email: str, password: str):
        self.fill_email(email)
        self.fill_password(password)
        with self.page.expect_response(self.LOGIN_RESPONSE_URL) as response_info:
            with self.page.expect_event("dialog") as dialog_info:
                self.go_button.click()
        return response_info.value, dialog_info.value

    @allure.step("Авторизоваться валидными данными")
    def login(self, email: str, password: str):
        response, dialog = self.submit_credentials(email, password)
        assert dialog.message == self.SUCCESS_MESSAGE
        with self.page.expect_event("load"):
            dialog.accept()
        return response

    @allure.step("Отправить неверные учётные данные")
    def login_with_invalid_credentials(self, email: str, password: str):
        response, dialog = self.submit_credentials(email, password)
        assert dialog.message == self.REQUEST_ERROR_MESSAGE
        dialog.accept()
        return response

    @allure.step("Проверить, что кнопка LOGOUT отображается")
    def should_show_logout(self):
        self.check_visible(self.logout_button)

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

    def cookie(self, name: str):
        matches = [item for item in self.page.context.cookies() if item["name"] == name]
        return matches[0] if matches else None
