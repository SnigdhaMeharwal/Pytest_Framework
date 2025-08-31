import time

import pytest
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

def launch_browser():
    driver = webdriver.Chrome()
    driver.get('https://opensource-demo.orangehrmlive.com/')
    driver.maximize_window()
    time.sleep(3)
    return driver

def login_app(driver):
    driver.find_element(By.NAME, 'username').send_keys('admin')
    driver.find_element(By.NAME, 'password').send_keys('admin123')
    driver.find_element(By.XPATH, '//button[text()=" Login "]').click()
    time.sleep(3)

def click_by_link_text(driver, link_text):
    driver.find_element(By.LINK_TEXT, link_text).click()
    time.sleep(3)

def click_by_xpath(driver, xpath):
    driver.find_element(By.XPATH, xpath).click()
    time.sleep(3)

def send_data_by_xpath(driver, xpath, data):
    driver.find_element(By.XPATH, xpath).send_keys(data)
    time.sleep(3)

# @pytest.mark.usefixtures()
def test_add_new_user(driver):

    # driver= launch_browser()
    # driver =webdriver.Chrome()
    # driver.get('https://opensource-demo.orangehrmlive.com/')
    # driver.maximize_window()
    # time.sleep(3)

    # 1. Login as Admin.
    # login_app(driver)
    # driver.find_element(By.NAME, 'username').send_keys('admin')
    # driver.find_element(By.NAME, 'password').send_keys('admin123')
    # driver.find_element(By.XPATH, '//button[text()=" Login "]').click()
    # time.sleep(3)

    # assert "Dashboard" in driver.h

    # 2. Navigate to Admin → User Management → Users.

    click_by_link_text(driver, 'Admin')
    # driver.find_element(By.LINK_TEXT, 'Admin').click()
    # time.sleep(3)

    driver.find_element(By.XPATH, '//span[text()="User Management "]').click()
    time.sleep(3)

    click_by_link_text(driver, 'Users')
    # driver.find_element(By.LINK_TEXT, 'Users').click()
    # time.sleep(3)

    # 3. Click Add.
    click_by_xpath(driver, '//button[text()=" Add "]')
    # driver.find_element(By.XPATH, '//button[text()=" Add "]').click()
    # time.sleep(3)

    # 4. Fill details:
    #     User Role: `ESS`
    # create unique xpath for --select--
    driver.find_element(By.XPATH, '//label[text()="User Role"]//parent::div//following-sibling::div').click()
    driver.find_element(By.XPATH, '(//div[@class="oxd-select-text-input"])[1]').send_keys(Keys.ARROW_DOWN*2)
    driver.find_element(By.XPATH, '(//div[@class="oxd-select-text-input"])[1]').send_keys(Keys.ENTER)
    text_cat =driver.find_element(By.XPATH, '(//div[@class="oxd-select-text-input"])[1]').get_attribute('value')
    print(f"value selected: {text_cat}")
    # assert text_cat == 'ESS', "ESS not selected"
    # driver.find_element(By.XPATH, '//div[text()="ESS"]').click()

    #     Employee Name: `Orange Test`
    send_data_by_xpath(driver, '//input[@placeholder="Type for hints..."]', 'Orange  Test')
    driver.find_element(By.XPATH, '//input[@placeholder="Type for hints..."]').send_keys(Keys.ARROW_DOWN)
    driver.find_element(By.XPATH, '//input[@placeholder="Type for hints..."]').send_keys(Keys.ENTER)
    # driver.find_element(By.XPATH, '//input[@placeholder="Type for hints..."]').send_keys('Orange  Test')

    #     Username: `linda.ess`
    send_data_by_xpath(driver, '//label[text()="Username"]//parent::div//following-sibling::div/input', 'OrangeTest1')
    # driver.find_element(By.XPATH, '//label[text()="Username"]//parent::div//following-sibling::div/input').send_keys('OrangeTest1')

    #     Status: `Enabled`
    # --select--
    driver.find_element(By.XPATH, '//label[text()="Status"]//parent::div//following-sibling::div').click()
    driver.find_element(By.XPATH, '(//div[@class="oxd-select-text-input"])[2]').send_keys(Keys.ARROW_DOWN)
    driver.find_element(By.XPATH, '(//div[@class="oxd-select-text-input"])[2]').send_keys(Keys.ENTER)

    # driver.find_element(By.XPATH, '//div[text()="Enabled"]').click()

    #     Password and Confirm Password: `SecurePass123`
    send_data_by_xpath(driver, '//label[text()="Password"]//parent::div//following-sibling::div/input', 'OTPass123')
    # driver.find_element(By.XPATH, '//label[text()="Password"]//parent::div//following-sibling::div/input').send_keys('OTPass123')
    send_data_by_xpath(driver, '//label[text()="Confirm Password"]//parent::div//following-sibling::div/input', 'OTPass123')
    # driver.find_element(By.XPATH, '//label[text()="Confirm Password"]//parent::div//following-sibling::div/input').send_keys('OTPass123')
    # time.sleep(3)

    # 5. Click Save.
    click_by_xpath(driver, '//button[text()=" Save "]')
    # driver.find_element(By.XPATH,'//button[text()=" Save "]').click()
    # time.sleep(3)
    # 6. Search for the username `linda.ess` in the user list.
    click_by_xpath(driver, '//i[@class="oxd-icon bi-caret-up-fill"]')
    # driver.find_element(By.XPATH, '//i[@class="oxd-icon bi-caret-up-fill"]').click()
    # time.sleep(3)
    send_data_by_xpath(driver, '//label[text()="Username"]//parent::div//following-sibling::div/input', 'OrangeTest1')
    # driver.find_element(By.XPATH, '//label[text()="Username"]//parent::div//following-sibling::div/input').send_keys('OrangeTest1')


    # 7. Verify the user is created and status is Enabled.
    #     user is created
    assert "(1) Record Found" in driver.find_element(By.CSS_SELECTOR, ".orangehrm-paper-container div div span").text, "Employee searched not found"
    #  status is enabled -- data not in a table
