from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MenuPage:
    def __init__(self, driver):
        self.driver = driver

    menu_button = (By.ID, "react-burger-menu-btn")
    logout_link = (By.ID, "logout_sidebar_link")

    def open_menu(self):
        self.driver.find_element(*self.menu_button).click()

    def click_logout(self):
        wait = WebDriverWait(self.driver, 10)
        logout_element = wait.until(
            EC.element_to_be_clickable(self.logout_link)
        )
        logout_element.click()