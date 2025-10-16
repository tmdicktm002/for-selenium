# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import logging
#
# # logging.basicConfig(level=logging.DEBUG) #顯示log
# # driver = webdriver.Chrome() # 启动浏览器
# # selenium4.1x以後不需要指定 driver 路徑，Selenium 會自動下載正確版本的ChromeDriver driver
# driver = webdriver.Chrome()
# driver.get('https://www.baidu.com') # 访问指定页面
# driver.find_element(By.XPATH, '//*[@id="chat-textarea"]').send_keys("北京天气")
# driver.find_element(By.XPATH, '//*[@id="chat-submit-button"]').click()
# time.sleep(5)
# driver.quit() # 关闭浏览器
