import pytest

from commons.page_list import UserAddressIndex, UserAddressSaveInfo


@pytest.fixture
def get_user_address_index(user_driver):
    user_driver.get('http://116.62.63.211/shop/useraddress/index.html')

# 正例
def test_new_address(user_driver, del_all_address, get_user_address_index):
    page = UserAddressIndex(user_driver) # 实例化PO
    page.new_address()  # 打开新的页面

    page = UserAddressSaveInfo(user_driver)  # 重新实例化PO
    msg = page.save("第一个地址", '北凡', '1311112222', 'XX胡同1号', '湖南省', '长沙市', '芙蓉区')

    assert msg == '操作成功'

# 反例
def test_new_address_fail(user_driver, del_all_address, get_user_address_index):
    page = UserAddressIndex(user_driver)
    page.new_address()  # 打开新的页面

    page = UserAddressSaveInfo(user_driver)  # 重新实例化PO
    msg = page.save("第一个地址", '', '1311112221', 'XX胡同1号', '湖南省', '长沙市', '芙蓉区')

    assert msg == '姓名格式 2~16 个字符之间'


def test_update_address(user_driver, del_all_address, get_user_address_index):
    page = UserAddressIndex(user_driver)
    page.edit_address()  # 打开新的页面

    page = UserAddressSaveInfo(user_driver)  # 重新实例化PO
    msg = page.save("第二个地址", '百里', '1911112222', 'XX胡同999号', '湖南省', '长沙市', '天心区')

    assert msg == '操作成功'


def test_del_address(user_driver, del_all_address, get_user_address_index):
    page = UserAddressIndex(user_driver)
    msg = page.del_address()  # 打开新的页面

    assert msg == '删除成功'
