from selenium import webdriver
from selenium.webdriver.common.by import By


def del_all(driver: webdriver.Chrome):
    driver.get('http://116.62.63.211/shop/useraddress/index.html')

    del_btn_list = driver.find_elements(By.XPATH, '//a[text()=" 删除"]')
    # print('删除按钮的数量', len(del_btn_list))
    # 定位所有的删除按钮，变相得到数据数量

    for i in del_btn_list:
        driver.get('http://116.62.63.211/shop/useraddress/index.html')
        el = driver.find_element(By.XPATH, '//a[text()=" 删除"]')
        el.click()
        #                                            //*[@id="am-modal-xgnkq"]/div/div[3]/span[2]
        el = driver.find_element(By.XPATH, '//span[text()="确定"]')
        el.click()

