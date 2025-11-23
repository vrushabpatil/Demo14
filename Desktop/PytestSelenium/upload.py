from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
import openpyxl

def update_excel_data(file_path, searchTerm, colName, newValue):
    book = openpyxl.load_workbook(file_path)
    sheet = book.active
    Dict = {}

    # Find column
    for i in range(1, sheet.max_column+1):
        if sheet.cell(row=1, column=i).value == colName:
            Dict['col'] = i

    # Find row
    for i in range(1, sheet.max_row+1):
        for j in range(1, sheet.max_column+1):
            if sheet.cell(row=i, column=j).value == searchTerm:
                Dict['row'] = i

    # Update the cell
    sheet.cell(row=Dict['row'], column=Dict['col']).value = newValue
    book.save(file_path)

file_path = "/Users/vrushabpatil/Downloads/download.xlsx"
fruit_name = "Apple"
newValue = "990"

driver = webdriver.Chrome()
driver.get("http://www.rahulshettyacademy.com/upload-download-test")
driver.implicitly_wait(5)
driver.maximize_window()

driver.find_element(By.CSS_SELECTOR, "button[id='downloadButton']").click()

# ✅ Call with correct arguments
update_excel_data(file_path, fruit_name, "price", newValue)

file_input1 = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
file_input1.send_keys(file_path)

wait = WebDriverWait(driver, 10)
toast_locator = (By.CSS_SELECTOR, ".Toastify__toast-body div:nth-child(2)")
wait.until(expected_conditions.visibility_of_element_located(toast_locator))
print(driver.find_element(*toast_locator).text)

