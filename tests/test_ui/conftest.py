import allure
import pytest
from playwright.sync_api import sync_playwright
from config.settings import settings


@pytest.fixture(scope="session")
def browser():
    with(sync_playwright() as playwright):
        browser = playwright.chromium.launch(
            headless=False,
            args=[
                "--disable-popup-blocking"
            ]#, slow_mo=500
        )
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context(**_set_browser_context())

    page = context.new_page()
    #page.on("dialog", lambda dialog: dialog.dismiss()) #Крашит тесты, я бы лучше отдал это на аутсорс Ивану, т.к он занимается авторизацией, где и используется алерт
    page.set_default_timeout(5_000)
    page.set_default_navigation_timeout(5_000)
    page.goto(settings.UI_BASE_URL)

    yield page

    context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(
                page.screenshot(),
                name="screenshot on fail",
                attachment_type=allure.attachment_type.PNG,
            )


def _set_browser_context():
    return {
        "viewport": {
            "width": 1920,
            "height": 1080,
        },
        "locale": "ru-RU",
        "timezone_id": "Europe/Moscow",
        "ignore_https_errors": True,
    }
