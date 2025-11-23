import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

expectedList = ['Cucumber - 1 Kg','Raspberry - 1/4 Kg','Strawberry - 1/4 Kg']
actualList = []

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise")
driver.maximize_window()
driver.implicitly_wait(5)
driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("ber")
time.sleep(2)
results = driver.find_elements(By.XPATH,"//div[@class='products']/div")
print(len(results))
assert len(results)>0

for result in results:
    actualList.append(result.find_element(By.XPATH,"h4").text)
    result.find_element(By.XPATH,"div/button").click()

assert actualList==expectedList

driver.find_element(By.CSS_SELECTOR,"img[alt='Cart']").click()
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()

#time.sleep(2)
sum = 0
prices =driver.find_elements(By.CSS_SELECTOR,"tr td:nth-child(5) p")
for price in prices:
    sum +=int(price.text)
print(sum)

driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
wait =WebDriverWait(driver,10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))
print(driver.find_element(By.CSS_SELECTOR,".promoWrapper").text)

total_amount =driver.find_element(By.CSS_SELECTOR,".totAmt").text
assert int(total_amount) == sum

discount_amount = driver.find_element(By.CSS_SELECTOR,".discountAmt").text
assert sum >= float(discount_amount)