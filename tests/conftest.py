import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait

from commons.user_action import login, logout
from commons.address_action import del_all


@pytest.fixture(scope='session')
def user_driver():
    """返回已登录的浏览器"""
    driver = webdriver.Chrome()  # 启动浏览器
    driver.implicitly_wait(3)
    driver.wait = WebDriverWait(driver, 10)   # 显示等待
    # driver.implicitly_wait(10)

    login(driver)  # 登录账号

    yield driver  # 返回浏览器

    logout(driver)  # 退出账号

    driver.quit()  # 关闭浏览器


@pytest.fixture(scope='session')
def del_all_address(user_driver):

    yield
    del_all(user_driver)
