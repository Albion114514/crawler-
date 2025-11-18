# Selenium元素信息获取小案例
# 功能：打开百度首页，定位关键元素并提取其属性、文本等信息

# 导入必要模块
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import sys
import time

# 确保中文正常显示
sys.stdout.reconfigure(encoding='utf-8')

# 初始化浏览器驱动
driver_path = 'chromedriver.exe'  # 请替换为你的chromedriver路径
service = Service(executable_path=driver_path)
browser = webdriver.Chrome(service=service)

try:
    # 打开百度首页
    browser.get('https://www.baidu.com/')
    # 等待页面加载
    time.sleep(2)

    # 1. 定位百度搜索框并获取信息
    search_input = browser.find_element(By.ID, 'kw')  # 通过id定位搜索框
    print("=== 百度搜索框信息 ===")
    print(f"标签名: {search_input.tag_name}")  # 获取标签名
    print(f"name属性值: {search_input.get_attribute('name')}")  # 获取name属性
    print(f"class属性值: {search_input.get_attribute('class')}")  # 获取class属性
    print(f"默认提示文本: {search_input.get_attribute('placeholder')}")  # 获取placeholder属性

    # 2. 定位百度搜索按钮并获取信息
    search_button = browser.find_element(By.ID, 'su')  # 通过id定位搜索按钮
    print("\n=== 百度搜索按钮信息 ===")
    print(f"按钮类型: {search_button.get_attribute('type')}")  # 获取type属性
    print(f"按钮value值: {search_button.get_attribute('value')}")  # 获取value属性（按钮显示文本）
    print(f"按钮尺寸: 宽={search_button.get_attribute('width')}, 高={search_button.get_attribute('height')}")

    # 3. 定位"新闻"链接并获取信息
    news_link = browser.find_element(By.LINK_TEXT, '新闻')  # 通过链接文本定位
    print("\n=== 新闻链接信息 ===")
    print(f"链接文本: {news_link.text}")  # 获取可见文本
    print(f"链接地址: {news_link.get_attribute('href')}")  # 获取href属性（链接地址）
    print(f"链接父标签: {news_link.find_element(By.XPATH, '..').tag_name}")  # 获取父标签名

finally:
    # 停留3秒后关闭浏览器
    time.sleep(3)
    browser.quit()