from playwright.sync_api import Page, expect
from config.settings import settings
from pages.base_page import BasePage


class LoginPage(BasePage):

    @property
    def email_field(self):
        return self.find('input[name="email"]')
    @property
    def password_field(self):
        return self.find('input[name="password"]')
    @property
    def login_button(self):
        return self.find('.btn-primary:text("GO")')
    @property
    def title(self):
        return self.find('card-title')


    def open(self):
        self.open_page('/')
        return self

    def check_open_page(self):
        title = self.title.text
        assert title == settings.settings.TITLE


    def login(self, username: str, password: str):
        # Заполняем форму логина
        self.email_field.send_keys(username)
        self.password_field.send_keys(password)
        # Нажимаем кнопку GO
        self.login_button.click()
        return self
