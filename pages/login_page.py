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
        return self.find('div.card-title.h5')


    def open(self):
        self.open_page('')
        return self

    def check_open_page(self):
        title = self.title.inner_text()
        assert title == "Authorization"
        return self


    def login(self, username: str, password: str):
        # Заполняем форму логина
        self.email_field.fill(username)
        self.password_field.fill(password)
        # Нажимаем кнопку GO
        self.login_button.click()
        return self
