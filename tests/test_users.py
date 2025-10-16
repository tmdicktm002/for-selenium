import time
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait

from commons.user_action import login, logout

img_path = 'data/cat.jpg'  # 不需要变化、不需要后置的特殊前置条件，可以写出变量


# 一定要写相对路径

@pytest.fixture
def user_driver():
    """返回已登录的浏览器"""
    driver = webdriver.Chrome()  # 启动浏览器
    driver.wait = WebDriverWait(driver, 10)
    # driver.implicitly_wait(10)

    login(driver)  # 登录账号

    yield driver  # 返回浏览器

    logout(driver)  # 退出账号

    driver.quit()  # 关闭浏览器


def test_upload_img(user_driver):
    # 1. 进入个人资料
    user_driver.get('http://116.62.63.211/shop/personal/index.html')

    # 2. 点击头像的【修改】按钮
    el = user_driver.find_element('xpath', '/html/body/div[4]/div[3]/div/dl/dd[1]/span/a')
    el.click()

    # 3. 发送文件路径
    el = user_driver.find_element('xpath', '//*[@id="user-avatar-popup"]/div/div[2]/form/div[2]/div/input')

    #  技巧：相对转绝对
    path = Path(img_path)
    abs_path = str(path.absolute())
    print('文件的绝对路径', abs_path)

    el.send_keys(abs_path)  # 要求传递绝对路径

    # 4.点击【确认上传】按钮
    el = user_driver.find_element('xpath', '//*[@id="user-avatar-popup"]/div/div[2]/form/button')

    # el.click() # 出现 ElementNotInteractableException

    def f(x):
        try:
            el.click()
            return True
        except:
            return False

    user_driver.wait.until(f)

    # 1. time.sleep
    # 2. 显式等待

    # 5. 获取系统提示
    def f(x):
        try:
            user_driver.find_element('xpath', '/html/body/div[10]/div/p')
            return True
        except:
            return False

    user_driver.wait.until(f)

    el = user_driver.find_element('xpath', '/html/body/div[10]/div/p')
    msg = el.text

    # 6. 断言：系统提示

    assert msg == '上传成功'
