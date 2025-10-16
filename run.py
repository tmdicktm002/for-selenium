import pytest
import os

pytest.main()  # 启动测试框架, 自动生成allure数据

os.system('allure generate -c -o report  allure-results')  # 手动生成allure报告