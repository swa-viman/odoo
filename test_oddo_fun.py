import pytest
from selenium import webdriver
from selenium.webdriver.common.by import  By
import time

@pytest.fixture()
def browser():
    driver=webdriver.Chrome()
    driver.get("https://anil1.odoo.com/web/login")
    driver.maximize_window()
    yield driver
    driver.quit()

email_locator = "//input [@id='login']"
pass_locator = "//input[@id='password']"
login_locator = "//button[@class='btn btn-primary float-start turnstile_1']"


@pytest.mark.parametrize('email,password,expected_result',[
    ("swavimanbehera124@gmail.com","swavibibek@1","databases")
])
def test_oddo_login(browser,email,password,expected_result):
    browser.implicitly_wait(10)
    email_input=browser.find_element(By.XPATH,email_locator)
    pass_input=browser.find_element(By.XPATH,pass_locator)
    login_button=browser.find_element(By.XPATH,login_locator)

    # email_input.clear()
    # pass_input.clear()

    email_input.send_keys(email)
    pass_input.send_keys(password)

    login_button.click()
    time.sleep(10)

    if expected_result == 'databases':
        assert '/databases' in browser.current_url

