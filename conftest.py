import allure
import pytest
from playwright.sync_api import sync_playwright


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        default="chrome",
        choices=["chrome", "firefox"]
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False
    )


@pytest.fixture
def page(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    with sync_playwright() as p:
        if browser_name == "chrome":

            browser = p.chromium.launch(
                channel="chrome",
                headless=headless,
                args=[
                    "--start-maximized",
                    "--disable-notifications",
                    "--disable-popup-blocking",
                    "--disable-infobars",
                ]
            )
        elif browser_name == "firefox":
            browser = p.firefox.launch(headless=headless)

        # no_viewport=True нужен, чтобы сработал аргумент --start-maximized
        context = browser.new_context(no_viewport=True)


        page = context.new_page()
        yield page

        context.close()
        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("browser")
        if page:
            allure.attach(
                page.get_screenshot_as_png(),
                name="screenshot on fail",
                attachment_type=allure.attachment_type.PNG,
            )