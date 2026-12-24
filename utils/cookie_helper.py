from playwright.sync_api import Page

from config.settings import settings


def get_cookie(page: Page, name: str):
    matches = [item for item in page.context.cookies() if item["name"] == name]
    return matches[0] if matches else None


def should_not_have_jwt(page: Page) -> None:
    assert get_cookie(page, "jwt") is None
    assert "jwt=" not in page.evaluate("document.cookie")


def should_have_jwt(page: Page, token: str | None = None) -> None:
    jwt = get_cookie(page, "jwt")
    assert jwt is not None
    assert jwt["value"]
    if token is not None:
        assert jwt["value"] == token


def add_cookie(page: Page, name: str, value: str) -> None:
    page.context.add_cookies(
        [
            {
                "name": name,
                "value": value,
                "url": f"{settings.UI_BASE_URL}/",
                # Logout приложения удаляет все cookie, доступные из
                # document.cookie. HttpOnly-cookie он тронуть не должен.
                "httpOnly": True,
            }
        ]
    )


def should_keep_cookie(page: Page, name: str, value: str) -> None:
    cookie = get_cookie(page, name)
    assert cookie is not None
    assert cookie["value"] == value
    assert cookie["httpOnly"] is True
