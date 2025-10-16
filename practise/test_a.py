# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# # 首頁搜尋框
# # <input id="search-input" name="wd"
# # type="text" placeholder="其实搜索很简单^_^ !" value="" autocomplete="off">
#
# driver = webdriver.Chrome()
# driver.get('http://116.62.63.211/shop/') # 访问指定页面
#
# driver.find_element(By.ID, 'search-input').send_keys('id')
# driver.find_element(By.NAME, 'wd').send_keys('name')
# driver.find_element(By.TAG_NAME, 'input').send_keys('tag_name_input')
# input()
#
# # 登入按鈕
# # <a href="http://116.62.63.211/shop/user/logininfo.html">登录</a>
#
# a = driver.find_element(By.LINK_TEXT,'登录') #精確匹配(a標籤only)
# print(a.get_attribute('href'))
# b = driver.find_element(By.PARTIAL_LINK_TEXT,'登') #模糊匹配(a標籤only)
# print(b.get_attribute('href'))
# input()