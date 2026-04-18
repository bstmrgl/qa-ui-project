from selenium.webdriver.common.by import By


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    add_to_cart_backpack_button = (By.ID, "add-to-cart-sauce-labs-backpack")
    shopping_cart_link = (By.CLASS_NAME, "shopping_cart_link")
    cart_badge = (By.CLASS_NAME, "shopping_cart_badge")
    inventory_container = (By.ID, "inventory_container")

    def is_inventory_page_displayed(self):
        return self.driver.find_element(*self.inventory_container).is_displayed()

    def add_backpack_to_cart(self):
        self.driver.find_element(*self.add_to_cart_backpack_button).click()

    def click_cart(self):
        self.driver.find_element(*self.shopping_cart_link).click()

    def get_cart_badge_text(self):
        return self.driver.find_element(*self.cart_badge).text