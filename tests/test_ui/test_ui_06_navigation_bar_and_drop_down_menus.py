# ●	Проверить отображение бренда PFLB Test-API.
# ●	Проверить наличие меню Users, Cars, Houses и всех ссылок верхнего меню.
# ●	Для Users проверить пункты: Read all, Read user with cars, Create new, Add money, Buy or sell car, Settle to house, Issue a loan.
# ●	Для Cars проверить пункты: Read all, Create new, Buy or sell car.
# ●	Для Houses проверить пункты: Read all, Read one by ID, Create new, Settle or evict user.
# ●	Проверить корректность href, открытие и закрытие dropdown по клику.
# ●	Проверить доступность меню с клавиатуры (Tab, Enter).
# ●	Проверить ссылки All POST, All DELETE, Swagger-dev JS (Deprecated), Swagger-dev MVC, Swagger-master MVC и корректность открытия в нужной вкладке.

import allure
from playwright.sync_api import expect
from pages.authorization_page import AuthorizationPage
from pages.components.headers import Headers, MenuBar, DropdownItem
from config.settings import settings


@allure.epic("UI — Навигация")
@allure.feature("UI-05. Проверка навигационной панели (Navbar)")
def test_ui_06_navigation_bar_and_drop_down_menus(page):
    """
    Полная проверка навбара:
    - Бренд
    - Меню и пункты
    - Href
    - Открытие в новой вкладке
    - Клавиатура
    """
    login_page = AuthorizationPage(page)
    login_page.open().should_be_open()

    # Авторизуемся, чтобы меню было видно (если оно скрыто для гостей)
    login_page.login(settings.UI_USER, settings.UI_PASSWORD).should_be_open()

    header = Headers(page)

    # 1. Проверить отображение бренда PFLB Test-API
    header.should_display_brand()

    # 2. Проверить наличие меню Users, Cars, Houses
    header.should_have_main_menus()

    # === ПРОВЕРКА ПУНКТОВ МЕНЮ USERS ===
    allure.step("Проверка пунктов меню Users")
    header.open_dropdown(header.users_menu_btn, "Users")

    items_users = [
        header.user_read_all,
        header.user_read_with_cars,
        header.user_create_new,
        header.user_add_money,
        header.user_buy_sell_car,
        header.user_settle_to_house,
        header.user_issue_loan,
    ]
    for item in items_users:
        expect(item).to_be_visible()

    header.close_dropdown()

    # === ПРОВЕРКА ПУНКТОВ МЕНЮ CARS ===
    allure.step("Проверка пунктов меню Cars")
    header.open_dropdown(header.cars_menu_btn, "Cars")

    items_cars = [
        header.car_read_all,
        header.car_create_new,
        header.car_buy_sell,
    ]
    for item in items_cars:
        expect(item).to_be_visible()

    header.close_dropdown()

    # === ПРОВЕРКА ПУНКТОВ МЕНЮ HOUSES ===
    allure.step("Проверка пунктов меню Houses")
    header.open_dropdown(header.houses_menu_btn, "Houses")

    items_houses = [
        header.house_read_all,
        header.house_read_one_by_id,
        header.house_create_new,
        header.house_settle_evict,
    ]
    for item in items_houses:
        expect(item).to_be_visible()

    header.close_dropdown()

    # === ПРОВЕРКА HREF И ОТКРЫТИЕ В НОВОЙ ВКЛАДКЕ ===
    allure.step("Проверка ссылок All POST, All DELETE и Swagger")

    # Конфигурация: ожидаемое поведение ссылок
    links_behavior = {
        "All POST": {
            "locator": header.link_all_post,
            "expected_href": "#/create/all",
            "should_open_in_new_tab": True
        },
        "All DELETE": {
            "locator": header.link_all_delete,
            "expected_href": "#/delete/all",
            "should_open_in_new_tab": True
        },
        "Swagger-dev JS": {
            "locator": header.link_swagger_js,
            "expected_href": "#/swagger",
            "should_open_in_new_tab": False
        },
        "Swagger-dev MVC": {
            "locator": header.link_swagger_mvc_dev,
            "expected_href": "/swagger-ui/index.html",
            "should_open_in_new_tab": True
        },
        "Swagger-master MVC": {
            "locator": header.link_swagger_mvc_master,
            "expected_href": "/swagger-ui/index.html",
            "should_open_in_new_tab": True
        }
    }

    allure.step("Проверка места открытия ссылок")
    for link_name, config in links_behavior.items():
        allure.step(f"Проверка ссылки: {link_name}")

        # 1. Проверяем href (до клика) — убеждаемся, что ссылка ведёт куда нужно
        header.check_href(config["locator"], config["expected_href"])

        # 2. Проверяем место открытия (новая/текущая вкладка)
        header.check_tab_after_click(
            config["locator"],
            config["should_open_in_new_tab"],
            link_name
        )

    # === ПРОВЕРКА ДОСТУПНОСТИ С КЛАВИАТУРЫ ===
    allure.step("Проверка навигации с клавиатуры (Tab, Enter)")

    # Фокус на кнопке Users
    header.users_menu_btn.focus()
    # Проверка, что она получила фокус (aria-expanded может меняться, но визуально фокус есть)
    expect(header.users_menu_btn).to_be_focused()

    # Нажимаем Enter, чтобы раскрыть меню
    header.users_menu_btn.press("Enter")
    for item in items_users:
        expect(item).to_be_visible()

    # Нажимаем Enter ещё раз, чтобы скрыть меню
    page.keyboard.press('Enter')
    for item in items_users:
        expect(item).not_to_be_visible()

    # Переходим к следующемю меню через Tab
    page.keyboard.press('Tab')
    # Нажимаем Enter, чтобы раскрыть меню
    page.keyboard.press('Enter')
    #это должны быть Cars
    for item in items_cars:
        expect(item).to_be_visible()

    # Нажимаем Enter ещё раз, чтобы скрыть меню
    page.keyboard.press('Enter')
    for item in items_cars:
        expect(item).not_to_be_visible()

    # Переходим к следующемю меню через Tab
    page.keyboard.press('Tab')
    # Нажимаем Enter, чтобы раскрыть меню
    page.keyboard.press('Enter')
    # это должны быть houses
    for item in items_houses:
        expect(item).to_be_visible()


