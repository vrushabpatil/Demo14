from selenium.webdriver.common.by import By

from pageObject.checkoutConfirmation import Checkout_Confirmation
from utils.browserUtils import BrowserUtils


class ShopPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.product_carts = (By.XPATH, "//div[@class='card h-100']")
        self.checkoutbutton = (By.CSS_SELECTOR, "a[class*='btn-primary']")

    def add_product_to_cart(self,product_name):
        # driver.find_element(By.CSS_SELECTOR, "a[href*='shop']").click()

        products = self.driver.find_elements(*self.product_carts)

        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a").text
            if productName == product_name:
                product.find_element(By.XPATH, "div/button").click()

    def go_to_cart(self):
        self.driver.find_element(*self.checkoutbutton).click()
        check_out_confirmation = Checkout_Confirmation(self.driver)
        return check_out_confirmation