import pytest
import yaml

from drivers.browser_setup import get_driver
from pages.login_page import LoginPage


@pytest.fixture(scope='session')
def config():
    with open("config/test_config.yaml", 'r') as f:
        return yaml.safe_load(f)

@pytest.fixture(params=["chrome"], scope="class")
def driver(request):
    browser=request.param
    web_driver=get_driver(browser)
    if request.cls:
        request.cls.driver = web_driver
    yield web_driver
    web_driver.quit()

@pytest.fixture(scope='class', autouse=True)
def login(driver, config):
    driver.get(config['base_url'])
    login_page= LoginPage (driver)
    login_page.login(config['username'], config['password'])
