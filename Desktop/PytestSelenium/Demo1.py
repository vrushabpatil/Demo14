import time


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver  .get("https://rahulshettyacademy.com/angularpractice/")


driver.find_element(By.NAME,"email").send_keys("vrushab@gmail.com")
driver.find_element(By.CSS_SELECTOR,"input[class ='form-control ng-untouched ng-pristine ng-invalid']").send_keys("vrushab")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("vrushab")
driver.find_element(By.ID,"exampleCheck1").click()
driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()

dropDown= Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
dropDown.select_by_visible_text("Female")

driver.find_element(By.XPATH,"//input[@value ='Submit']").click()
message = driver.find_element(By.CLASS_NAME,"alert-success").text
print(message)
assert "Success" in message
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("hello again")
time.sleep(2)
driver.close()