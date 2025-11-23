import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
time.sleep(5)
driver.get_screenshot_as_file(filename="screenshot.png")




