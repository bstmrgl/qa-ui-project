from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_successful_login(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url
    assert inventory_page.is_inventory_page_displayed()


def test_invalid_login(driver):
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("standard_user", "wrong_password")

    error_text = login_page.get_error_message()
    assert "Epic sadface" in error_text