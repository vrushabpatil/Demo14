import json

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from pageObject.checkoutConfirmation import Checkout_Confirmation
from pageObject.login import LoginPage
from pageObject.shop import ShopPage

#test_data_path = '/Users/vrushabpatil/Desktop/PytestSelenium/data/test_e2eFramework.json'
test_data_path = "data/test_e2eFramework.json"
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]

@pytest.mark.smoketest
@pytest.mark.parametrize("test_list_item",test_list)
def test_e2e(browserInstance,test_list_item):
    driver = browserInstance
    login_page = LoginPage(driver)

    print(login_page.getTitle())
    shop_page = login_page.login(test_list_item["userEmail"],test_list_item["userPassword"])
    shop_page.add_product_to_cart(test_list_item["productName"])
    print(shop_page.getTitle())
    check_out_confirmation = shop_page.go_to_cart()
    check_out_confirmation.checkout()
    check_out_confirmation.enter_delivery_address("India")
    check_out_confirmation.validate_order()
    print(shop_page.getTitle())










