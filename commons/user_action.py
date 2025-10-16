from selenium import webdriver
from selenium.webdriver.common.by import By
import  time

def login(driver: webdriver.Chrome):
    driver.get('http://116.62.63.211/shop/user/logininfo.html')  # 访问登入页面
    user_name = driver.find_element(By.XPATH, '/html/body/div[4]/div/div[2]/div[2]/div/div/div[1]/form/div[1]/input')
    user_pwd = driver.find_element(By.NAME, 'pwd')
    user_submit = driver.find_element(By.XPATH, '/html/body/div[4]/div/div[2]/div[2]/div/div/div[1]/form/div[3]/button')

    user_name.send_keys('dicksonchen')
    user_pwd.send_keys('tmdicktm002@')
    user_submit.click()

    time.sleep(1)
    msg = driver.find_element(By.XPATH, '/html/body/div[10]/div/p')
    assert msg.text == '登录成功'

def logout(driver: webdriver.Chrome):
    driver.get('http://116.62.63.211/shop/user/logout.html')  # 访问登出页面
    time.sleep(1)
