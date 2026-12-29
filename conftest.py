import pytest
from pages.login_page import LoginPage
from playwright.sync_api import expect
@pytest.fixture
def logged_in_standard_user(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    return page
    