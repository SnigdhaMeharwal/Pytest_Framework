import time

from selenium import webdriver


def get_driver(browser_name):
    if browser_name == 'chrome':
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options)
        time.sleep(3)
        return driver
    # elif browser_name == 'safari':
    #     return webdriver.Safari()
    else:
        raise ValueError(f'Browser {browser_name} not found')

