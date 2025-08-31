import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.find_element(By.NAME, 'username').send_keys("admin")
driver.find_element(By.NAME, 'password').send_keys("admin123")
driver.find_element(By.CSS_SELECTOR, 'orangehrm-login-button').click()
time.sleep(3)

driver.find_element(By.LINK_TEXT, 'Leave').click()
time.sleep(3)
driver.find_element(By.LINK_TEXT, 'Apply').click()
time.sleep(3)

