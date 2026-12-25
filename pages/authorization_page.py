import allure
from playwright.sync_api import Dialog

from pages.base_page import BasePage
from utils import cookie_helper


class AuthorizationPage(BasePage):

    SUCCESS_MESSAGE = "Successful authorization"
    VALIDATION_MESSAGE = "Incorrect input data"
    REQUEST_ERROR_MESSAGE = "Bad request"
    TITLE = "PFLB Test-API"
    LOGIN_RESPONSE_URL = "**/login"
    SUCCESS_STATUS = 202
    FORBIDDEN_STATUS = 403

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
        return self

    @allure.step("Проверить, что открыта форма Authorization")
    def should_be_open(self):
        self.check_title(self.TITLE)
        self.check_visible(self.title)
        self.check_visible(self.email_input)
        self.check_visible(self.password_input)
        self.check_visible(self.go_button)
        return self

    @allure.step("Ввести email {email}")
    def fill_email(self, email: str):
        self.email_input.fill(email)
        return self

    @allure.step("Ввести пароль")
    def fill_password(self, password: str):
        self.password_input.fill(password)
        return self

    @allure.step("Нажать GO и дождаться сообщения «{expected_message}»")
    def submit_and_accept_dialog(self, expected_message: str):
        messages: list[str] = []

        def accept_dialog(dialog: Dialog):
            messages.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", accept_dialog)
        self.go_button.click()
        assert messages == [expected_message]
        return self

    @allure.step("Ввести учётные данные и нажать GO")
    def submit_credentials(self, email: str, password: str):
        self.fill_email(email)
        self.fill_password(password)
        with self.page.expect_response(self.LOGIN_RESPONSE_URL) as response_info:
            with self.page.expect_event("dialog") as dialog_info:
                self.go_button.click()
        self.response = response_info.value
        self.dialog = dialog_info.value
        return self

    @allure.step("Авторизоваться валидными данными")
    def login(self, email: str, password: str):
        self.submit_credentials(email, password)
        assert self.dialog.message == self.SUCCESS_MESSAGE
        assert self.response.status == self.SUCCESS_STATUS
        with self.page.expect_event("load"):
            self.dialog.accept()
        return self

    @allure.step("Отправить неверные учётные данные")
    def login_with_invalid_credentials(self, email: str, password: str):
        self.submit_credentials(email, password)
        assert self.dialog.message == self.REQUEST_ERROR_MESSAGE
        assert self.response.status == self.FORBIDDEN_STATUS
        self.dialog.accept()
        return self

    @allure.step("Проверить, что кнопка LOGOUT отображается")
    def should_show_logout(self):
        self.check_visible(self.logout_button)
        return self

    @allure.step("Нажать LOGOUT")
    def logout(self):
        with self.page.expect_event("load"):
            self.logout_button.click()
        return self

    @allure.step("Проверить, что cookie jwt отсутствует")
    def should_not_have_jwt(self):
        cookie_helper.should_not_have_jwt(self.page)
        return self

    @allure.step("Проверить, что cookie jwt создана")
    def should_have_jwt(self, token: str | None = None):
        cookie_helper.should_have_jwt(self.page, token)
        return self

    @allure.step("Добавить cookie {name}")
    def add_cookie(self, name: str, value: str):
        cookie_helper.add_cookie(self.page, name, value)
        return self

    @allure.step("Проверить, что cookie {name} сохранилась")
    def should_keep_cookie(self, name: str, value: str):
        cookie_helper.should_keep_cookie(self.page, name, value)
        return self
