import time

from selenium import webdriver
from selenium.webdriver.common.by import By

chromeoptions=webdriver.ChromeOptions()
chromeoptions.add_argument('--start-maximized')
chromeoptions.add_argument('--disable-gpu')
chromeoptions.add_argument('--headless')
driver = webdriver.Chrome(chromeoptions)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
print(driver.title)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")


