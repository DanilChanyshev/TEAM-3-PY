import allure
from playwright.sync_api import sync_playwright

from config.settings import settings
from pages.login_page import LoginPage


@allure.epic("UI — Авторизация и доступ")
@allure.feature("UI-04. Защита маршрутов от неавторизованного доступа")
def test_ui_04_protected_routes_redirect_to_login():
    """
    UI-04. Защита маршрутов от неавторизованного доступа.
    """

    with (sync_playwright() as p):
        browser = p.chromium.launch(
            headless=False,
            args=["--disable-translate", "--disable-translate-new-ui", "--disable-extensions"]
        )
        context = browser.new_context()
        page = context.new_page()
        login_page = LoginPage(page)

        # 1. Открываем новую сессию, по умолчанию считаем что в новой сессии логина быть не должно, иначе - баг
        login_page.open().check_open_page()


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

        # 3. Авторизуемся
        login_page.login(settings.UI_USER, settings.UI_PASSWORD).check_open_page()

        # 4. Проверяем доступность маршрутов после входа
        for route in protected_routes:
            target_url = f"{settings.UI_BASE_URL}{route}"
            page.goto(target_url)

            current_url = page.url

            assert target_url == current_url, \
                (f"На маршруте {route} произошло перенаправление на экран авторизации. "
                 f"Ожидаемый URL: {target_url}, текущий URL: {current_url}")

        browser.close()
