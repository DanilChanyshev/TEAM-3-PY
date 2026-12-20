import allure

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
        return self.find('button.btn-primary:has-text("GO")')
    @property
    def title(self):
        return self.find('div.card-title.h5')

    @allure.step("Открываем страницу логина")
    def open(self):
        self.open_page('')
        return self

    @allure.step("Проверяем страницу логина")
    def check_open_page(self):
        title = self.title.inner_text()
        assert title == "Authorization"
        return self

    @allure.step("Выполняем логин")
    def login(self, username: str, password: str):
        # Заполняем форму логина
        self.email_field.fill(username)
        self.password_field.fill(password)
        # Нажимаем кнопку GO
        self.login_button.click()
        # Ожидаем появления диалога
        try:
            dialog = self.page.wait_for_event('dialog', timeout=5000)
            if "translate" in dialog.message.lower():
                dialog.dismiss()  # закрываем окно перевода
                print("[DIALOG] Диалог перевода закрыт после логина")
            else:
                # Для других диалогов (alert/confirm) принимаем
                dialog.accept()
                print(f"[DIALOG] Обработан диалог: {dialog.message}")
        except Exception as e:
            # Если диалога не было в течение таймаута — это нормально
            print(f"[DIALOG] Диалог не появился (ожидаемо): {e}")
        return self
