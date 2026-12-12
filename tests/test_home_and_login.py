
from pages.login_page import LoginPage


def test_home_page(page):
    home = LoginPage(page)

    home.open_home_page()

    assert home.get_title() == "The Internet"
    assert "Welcome to the-internet" in home.get_heading()
    assert home.get_example_links_count() > 0


def test_invalid_login(page):
    login = LoginPage(page)

    login.open_home_page()
    login.open_login_page()

    login.login("tomsmith", "wrong123")

    assert "/login" in page.url
    assert "Your password is invalid!" in login.get_message()


def test_valid_login_and_logout(page):
    login = LoginPage(page)

    login.open_home_page()
    login.open_login_page()

    login.login("tomsmith", "SuperSecretPassword!")

    assert "/secure" in page.url
    assert "You logged into a secure area!" in login.get_message()
    assert login.page.get_by_role("link", name="Logout").is_visible()

    login.logout()

    assert "/login" in page.url
    assert "You logged out of the secure area!" in login.get_message()
