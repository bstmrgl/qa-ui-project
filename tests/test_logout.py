from pages.login_page import LoginPage
from pages.menu_page import MenuPage


def test_logout(driver):
    login_page = LoginPage(driver)
    menu_page = MenuPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    menu_page.open_menu()
    menu_page.click_logout()

    assert "saucedemo.com" in driver.current_url