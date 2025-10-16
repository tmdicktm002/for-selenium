from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
from selenium.webdriver.common.by import By


class BasePage:

    def __init__(self, driver: webdriver.Chrome):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, xpath):
        def f(d):
            # 如果没有定位，就报错，然后重试
            return self.driver.find_element(By.XPATH, xpath)

        self.wait.until(f)

        return self.driver.find_element(By.XPATH, xpath)

    def find_elements(self, xpath):
        def f(d):
            # 如果没有定位，就返回空列表，然后重试
            return self.driver.find_elements(By.XPATH, xpath)

        self.wait.until(f)

        return self.driver.find_elements(By.XPATH, xpath)

    def click_by_js(self, el):
        self.driver.execute_script('arguments[0].click()', el)

    def get_msg(self):
        # 只进行等待
        self.wait.until(lambda x: x.find_element(By.XPATH, '//p[@class="prompt-msg"]').text != "")

        # 只读取内容
        el = self.find_element('//p[@class="prompt-msg"]')
        msg = el.text

        return msg

    def goto_iframe(self):
        iframe = self.find_element('//iframe[starts-with(@src,"http://116.62.63.211/")]')
        self.driver.switch_to.frame(iframe)

    def confirm(self):
        el = self.find_element('//span[text()="确定"]')
        el.click()
