from playwright.sync_api import Page
from config.playwrite_settings import UI_USER, UI_PASSWORD

def perform_login(page: Page) -> None:
    """
    Выполняет заполнение формы логина и отправку.
    Предполагается, что страница уже открыта и находится на экране логина.

    :param page: экземпляр страницы Playwright
    :raises TimeoutError: если элементы не найдены в течение таймаута
    """
    # Заполняем форму логина
    page.locator('input[name="email"]').fill(UI_USER)
    page.locator('input[name="password"]').fill(UI_PASSWORD)
    # Нажимаем кнопку GO
    page.locator('.btn-primary:text("GO")').click()
    # Ждём подтверждения авторизации (появление меню Users)
    page.locator('.dropdown-toggle:text("Users")').wait_for(timeout=8000)
