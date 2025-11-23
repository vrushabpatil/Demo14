def test_sort():
    from selenium import webdriver
    from selenium.webdriver.common.by import By

    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    driver.maximize_window()

    browserSortedVeggies = []

    driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()
    veggieWebElements = driver.find_elements(By.XPATH, "//tr/td[1]")

    for veggieWebElement in veggieWebElements:
        browserSortedVeggies.append(veggieWebElement.text)

    orginalVeggies = browserSortedVeggies.copy()
    browserSortedVeggies.sort()

    assert browserSortedVeggies == orginalVeggies

    driver.close()
