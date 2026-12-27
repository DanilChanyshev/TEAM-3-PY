import allure
from pages.login_page import LoginPage
from pages.authorization_page import AuthorizationPage
from config.settings import settings

@allure.epic("UI — Авторизация и доступ")
@allure.feature("UI-04. Защита маршрутов от неавторизованного доступа")
def test_ui_04_protected_routes_redirect_to_login(page):
    """
    UI-04. Защита маршрутов от неавторизованного доступа.
    """
    login_page = AuthorizationPage(page) #LoginPage(page)

    # 1. Открываем новую сессию, по умолчанию считаем что в новой сессии логина быть не должно, иначе - баг
    login_page.open().should_be_open()


    # 2. Проверяем редирект на логин и отсутствие защищённых форм
    protected_routes = [
        "#/create/user",
        "#/update/users/plusMoney",
        "#/delete/all",
        "#/read/userInfo",
        "#/update/users/buyCar",
        "#/update/houseAndUser",
        "#/update/Issue_A_Loan",
        "#/create/cars",
        "#/create/house"
    ]

    for route in protected_routes:
        target_url = f"{settings.UI_BASE_URL}{route}"
        page.goto(target_url)


        # Ждём появления шапки приложения как дополнительного подтверждения
        try:
            page.wait_for_selector('text="PFLB Test-API"', timeout=5000)
        except Exception as e:
            current_url = page.url
            # Создаём скриншот при ошибке
            screenshot_path = f"screenshots/login_error_{route.replace('/', '_')}.png"
            page.screenshot(path=screenshot_path)
            raise TimeoutError(
                f"На маршруте '{route}' не произошла переадресация на экран авторизации. "
                f"Не найдена шапка приложения (текст 'PFLB Test-API'). "
                f"Текущий URL: {current_url}. Ошибка: {str(e)}"
            ) from e

        # Проверяем редирект на экран авторизации (по URL)
        current_url = page.url
        expected_redirect_url = settings.UI_BASE_URL + "#/"
        assert expected_redirect_url in current_url, \
            f"На маршруте {route} не произошло перенаправление на экран авторизации. Ожидаемый URL: {expected_redirect_url}, текущий URL: {current_url}"

    # 3. Авторизуемся
    login_page.login(settings.UI_USER, settings.UI_PASSWORD).should_be_open()


    # 4. Проверяем доступность маршрутов после входа
    for route in protected_routes:
        target_url = f"{settings.UI_BASE_URL}{route}"
        page.goto(target_url)
        current_url = page.url


        assert target_url == current_url, (
            f"На маршруте {route} произошло перенаправление на экран авторизации. "
            f"Ожидаемый URL: {target_url}, текущий URL: {current_url}"
        )
