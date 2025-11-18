

import urllib.request
import urllib.parse
import sys
import json
import time
# 导入selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service  # 导入Service类

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

# 创建浏览器操作对象
driver_path = 'chromedriver.exe'

# 创建Service对象，指定驱动路径
service = Service(executable_path=driver_path)

# 初始化浏览器，传入service参数
browser = webdriver.Chrome(service=service)

url = 'https://www.jd.com/'

browser.get(url)
input()# 防止闪退


# 延迟x秒（让页面有时间显示），然后关闭浏览器
# time.sleep(60)
# browser.quit()  # 关闭浏览器及相关进程

content=browser.page_source
print(content)