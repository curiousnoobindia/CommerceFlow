from playwright.sync_api import Page , expect
from pages.login_page import LoginPage

def test_valid_login(page:Page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

def test_invalid_password(page:Page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user" , "secret_saucee")

    expect(login_page.errormsg).to_contain_text("Epic sadface: Username and password do not match any user in this service")

def test_empty_credentials(page:Page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("","")

    expect(login_page.errormsg).to_contain_text("Epic sadface: Username is required")