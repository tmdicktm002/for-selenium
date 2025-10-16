import time

from commons.base_page import BasePage


class UserAddressIndex(BasePage):
    btn_new_address = '/html/body/div[4]/div[3]/div/div[1]/button' #新增按鈕
    btn_edit_address = '//a[text()=" 编辑"]'
    btn_del_address = '//a[text()=" 删除"]'

    def new_address(self):
        el = self.find_element(self.btn_new_address)
        el.click()

        self.goto_iframe()

    def edit_address(self):
        el = self.find_element(self.btn_edit_address)
        el.click()

        self.goto_iframe()

    def del_address(self):
        el = self.find_element(self.btn_del_address)
        el.click()

        self.confirm()  # 通过父类点击确定
        msg = self.get_msg()  # 通过父类获取系统提示

        return msg


class UserAddressSaveInfo(BasePage):
    ipt_alias = '/html/body/div[1]/form/div[1]/input' #別名
    ipt_name = '/html/body/div[1]/form/div[2]/input'
    ipt_tel = '/html/body/div[1]/form/div[3]/input'
    ipt_address = '//*[@id="form-address"]'
    slc_province = '/html/body/div[1]/form/div[4]/div[1]/a/span'  # 省份
    slc_city = '/html/body/div[1]/form/div[4]/div[2]/a/span'  # 城市
    slc_county = '/html/body/div[1]/form/div[4]/div[3]/a/span'  # 区县
    btn_save = '/html/body/div[1]/form/div[7]/button'

    def set_province(self, province):
        el = self.find_element(self.slc_province)
        el.click()

        xpath = f'/html/body/div[1]/form/div[4]/div[1]/div/ul/li[text() = "{province}"]' #{province}變數可輸入不同省份參數
        el = self.find_element(xpath)
        el.click()

    def set_city(self, city):
        el = self.find_element(self.slc_city)
        el.click()

        xpath = f'/html/body/div[1]/form/div[4]/div[2]/div/ul/li[text()="{city}"]'
        el = self.find_element(xpath)
        el.click()

    def set_county(self, county):
        el = self.find_element(self.slc_county)
        el.click()

        xpath = f'/html/body/div[1]/form/div[4]/div[3]/div/ul/li[text()="{county}"]'
        el = self.find_element(xpath)
        el.click()

    def save(self, alias, name, tel, address, province, city, county):
        el = self.find_element(self.ipt_alias)
        el.clear()
        el.send_keys(alias)

        el = self.find_element(self.ipt_name)
        el.clear()
        el.send_keys(name)

        el = self.find_element(self.ipt_tel)
        el.clear()
        el.send_keys(tel)

        el = self.find_element(self.ipt_address)
        el.clear()
        el.send_keys(address)

        self.set_province(province)
        self.set_city(city)
        self.set_county(county)

        time.sleep(4)  # 等待编辑时，系统提示小时

        el = self.find_element(self.btn_save)
        el.click()
        try:
            el.click()  # 可能会失败，
        except:
            pass  # 失败时忽略

        msg = self.get_msg()

        return msg


class GoodsIndex(BasePage):
    btn_buy = '/html/body/div[4]/div[2]/div[2]/div/div[3]/div[2]/button[1]' #立即購買
    btn_car = '/html/body/div[4]/div[2]/div[2]/div/div[3]/div[2]/button[2]' #加入購物車

    def add_car(self):
        el = self.find_element(self.btn_car)
        el.click()

        return self.get_msg()

    def buy(self):
        el = self.find_element(self.btn_buy)
        el.click()


class CartIndex(BasePage):
    btn_all = '/html/body/div[5]/div/div[1]/label/span[1]/i[2]' #全選

    btn_buy = '/html/body/div[5]/div/div[2]/form/button'  #結算按鈕

    def select_by_no(self, no=1):
        xpath = f"/html/body/div[5]/table/tbody/tr[{no}]/td[1]/label/span/i[2]"  #單選
        el = self.find_element(xpath)
        el.click()

    def select_all(self):
        el = self.find_element(self.btn_all)
        el.click()

    def buy(self):
        el = self.find_element(self.btn_buy)
        el.click()


class BuyIndex(BasePage):
    select_pay = '/html/body/div[4]/div/div[4]/ul/li[1]' #付款方式
    btn_buy = '/html/body/div[4]/div/div[6]/div/form/div/button'  #提交訂單

    def buy_order(self):
        self.driver.maximize_window()
        el = self.find_element(self.select_pay)

        el.click()
        el = self.find_element(self.btn_buy)
        el.click()

        return self.get_msg()


class OrderIndex(BuyIndex):
    order_no = '/td[1]/p/strong'
    goods_name = '/td[1]/div[1]/div/a'
    order_amount = '/td[4]'
    btn_cancel = '/td[30]/button'
    btn_delete = '/td[30]/button'

    def get_order_xpath_by_no(self, no):
        xpath = f'/html/body/div[4]/div[3]/div/div[2]/form/div[3]/table/tbody/tr[{no}]'

        return xpath

    def get_order_no(self, no):
        xpath = self.get_order_xpath_by_no(no) + self.order_no

        el = self.find_element(xpath)

        order_no = el.text

        order_no = order_no.strip()  # 去除空格

        return order_no

    def get_goods_name(self, no):
        xpath = self.get_order_xpath_by_no(no) + self.goods_name

        el = self.find_element(xpath)

        goods_name = el.text

        goods_name = goods_name.strip()  # 去除空格

        return goods_name

    def get_order_amount(self, no):
        xpath = self.get_order_xpath_by_no(no) + self.order_amount

        el = self.find_element(xpath)

        order_amount = el.text

        order_amount = order_amount.strip()  # 去除空格
        order_amount = float(order_amount)  # 转为数字

        return order_amount

    def cancel(self, no):
        xpath = self.get_order_xpath_by_no(no) + self.btn_cancel

        el = self.find_element(xpath)
        el.click()

        self.confirm()

        return self.get_msg()

    def delete(self, no):
        xpath = self.get_order_xpath_by_no(no) + self.btn_delete

        def f(x):
            el = self.find_element(xpath)
            return el.text == '删除'

        self.driver.wait.until(f)  # 显式等待：删除按钮就绪
        el = self.find_element(xpath)
        el.click()

        self.confirm()
        return self.get_msg()

