import pytest
from playwright.sync_api import sync_playwright

from config.settings import settings
from utils.login_page_helper import perform_login
from pages.login_page import LoginPage


@pytest.mark.ui_04
def test_ui_04_protected_routes_redirect_to_login():
    """
    UI-04. Защита маршрутов от неавторизованного доступа.
    """

    with (sync_playwright() as p):
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # 1. Открываем новую сессию, по умолчанию считаем что в новой сессии логина быть не должно, иначе - баг
        page.goto(settings.settings.UI_BASE_URL)
        page.wait_for_selector('.btn-primary:text("GO")', timeout=5000)

        # 2. Проверяем редирект на логин и отсутствие защищённых форм
        protected_routes = [
            "#/create/user",
            "#/update/users/plusMoney",
            "#/delete/all",
        ]

        for route in protected_routes:
            target_url = f"{settings.UI_BASE_URL}{route}"
            page.goto(target_url)

            # Ждём появления формы логина как дополнительного подтверждения
            try:
                page.wait_for_selector('.btn-primary:text("GO")', timeout=5000)
            except Exception as e:
                current_url = page.url
                # Создаём скриншот при ошибке
                screenshot_path = f"screenshots/login_error_{route.replace('/', '_')}.png"
                page.screenshot(path=screenshot_path)
                raise TimeoutError(
                    f"На маршруте '{route}' не найдена кнопка логина ('.btn-primary:text(\"GO\")'). "
                    f"Текущий URL: {current_url}. Ошибка: {str(e)}"
                ) from e

            # Проверяем редирект на экран авторизации (по URL)
            current_url = page.url
            expected_redirect_url = settings.UI_BASE_URL + "#/"
            assert expected_redirect_url in current_url, \
                f"На маршруте {route} не произошло перенаправление на экран авторизации. Ожидаемый URL: {expected_redirect_url}, текущий URL: {current_url}"

            # Проверяем отсутствие защищённых форм (все типы)
            protected_form_selectors = [
                # Форма создания пользователя
                'input[id="first_name_send"]',
                'input[id="last_name_send"]',
                'input[id="age_send"]',
                'input[name="sex_send"]',

                # Форма добавления денег
                'input[id="money_send"]',
                'input[id="id_send"]',

                # Форма массового удаления (#/delete/all)
                'button:text("-- DELETE USER --")',
                'button:text("-- DELETE HOUSE --")',
                'button:text("-- DELETE CAR --")',
                'input[id="house_input"]',

                # Общие элементы
                '.tableButton.btn-primary'
            ]

            for selector in protected_form_selectors:
                is_visible = page.locator(selector).is_visible(timeout=1000)
                assert not is_visible, \
                    f"На маршруте {route} отображается защищённая форма: найден элемент '{selector}'"

        # 3. Авторизуемся
        perform_login(page)
        login_page = LoginPage(page)
        login_page.open().login(settings.UI_USER, settings.UI_PASSWORD)


        # 4. Проверяем доступность маршрутов после входа
        for route in protected_routes:
            target_url = f"{settings.UI_BASE_URL}{route}"
            page.goto(target_url)
            page.wait_for_timeout(1000)  # небольшой буфер

        browser.close()
