# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# # 1. 启动浏览器
# # 2. 访问被测页面：http://101.34.221.219:8010/
# # 3. 点击登录按钮：a: 登录
# # 4. 输入账号：Xpath="/html/body/div[4]/div/div[2]/div[2]/div/div/div[1]/form/div[1]/input"
# # 5. 输入密码: name="pwd"
# # 6. 点击登录：Xpath="/html/body/div[4]/div/div[2]/div[2]/div/div/div[1]/form/div[3]/button"
#
# driver = webdriver.Chrome()
# driver.implicitly_wait(10)  # 隐式等待
# driver.get('http://116.62.63.211/shop/')  # 访问指定页面
# driver.maximize_window()
#
# driver.find_element(By.LINK_TEXT, '登录').click()
# driver.find_element(By.XPATH, '/html/body/div[4]/div/div[2]/div[2]/div/div/div[1]/form/div[1]/input').send_keys(
#     'dicksonchen')
# driver.find_element(By.NAME, 'pwd').send_keys('tmdicktm002@')
# driver.find_element(By.XPATH, '/html/body/div[4]/div/div[2]/div[2]/div/div/div[1]/form/div[3]/button').click()
#
# # 定位系统提示
# a = driver.find_element(By.XPATH, '/html/body/div[10]/div/p')
# print(a.text)
