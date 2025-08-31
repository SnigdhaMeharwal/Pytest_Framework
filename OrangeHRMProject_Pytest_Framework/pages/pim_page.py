import time

from selenium.webdriver.common.by import By


class PIMPage:
    def __init__(self, driver):
        self.driver= driver

    def go_to_add_employee(self, first_name, last_name):
        self.driver.find_element(By.LINK_TEXT, "PIM").click()
        time.sleep(5)
        self.driver.find_element(By.XPATH, '//button[text()=" Add "]').click()
        time.sleep(3)
        self.driver.find_element(By.NAME, "firstName").send_keys(first_name)
        self.driver.find_element(By.NAME, "lastName").send_keys(last_name)
        emp_id= self.driver.find_element(By.XPATH, "//label[text()='Employee Id']/parent::div/following-sibling::div/input").get_attribute("value")
        self.driver.find_element(By.XPATH, '//button[text()=" Save "]').click()
        time.sleep(3)
        return emp_id

    def go_to_employee_list(self):
        self.driver.find_element(By.LINK_TEXT, "PIM").click()
        time.sleep(5)

    def search_employee(self, emp_id):
        self.driver.find_element(By.XPATH, "//label[text()='Employee Id']/parent::div/following-sibling::div/input").send_keys(emp_id)
        self.driver.find_element(By.XPATH, "//button[text()=' Search ']").click()
        time.sleep(3)
        assert "(1) Record Found" in self.driver.find_element(By.CSS_SELECTOR, ".orangehrm-paper-container div div span").text, "Employee searched not found"

