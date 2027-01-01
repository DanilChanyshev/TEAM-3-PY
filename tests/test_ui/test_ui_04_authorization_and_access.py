import allure
from playwright.sync_api import expect

from pages.authorization_page import AuthorizationPage
from config.settings import settings

@allure.story("UI-04")
@allure.title("UI-04. Защита маршрутов от неавторизованного доступа")
def test_ui_04_protected_routes_redirect_to_login(page):
    """
    UI-04. Защита маршрутов от неавторизованного доступа.
    """
    login_page = AuthorizationPage(page)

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
        (login_page
         .open_page(route)
         .should_be_open())

        # Проверяем редирект на экран авторизации (по URL)
        expected_redirect_url = settings.UI_BASE_URL + "/#/"
        expect(page).to_have_url(expected_redirect_url)

    # 3. Авторизуемся
    login_page.login(settings.UI_USER, settings.UI_PASSWORD).should_be_open()


    # 4. Проверяем доступность маршрутов после входа
    for route in protected_routes:
        target_url = f"{settings.UI_BASE_URL}/{route}"
        page.goto(target_url)

        expect(page).to_have_url(target_url)
