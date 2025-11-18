# Selenium元素定位及元素信息访问笔记
# 核心作用：Selenium操控浏览器的本质是通过定位页面中的元素（如输入框、按钮等），
# 进而对元素执行操作（点击、输入文本、获取信息等）。因此，精准定位元素是前提。

# 本文件既是“笔记”，也是一个可以直接运行的小脚本（以京东首页为例）。

# =========================
# 4.1 元素定位方法（概念）
# =========================
# Selenium提供了多种元素定位方式，需根据页面结构和元素特征选择合适的方法。
# 注意：Selenium 4.x版本后，以下旧方法（find_element_by_xxx）已被移除，
# 推荐使用新方法：find_element(By.XXX, '定位表达式')
# 需导入：
#   from selenium.webdriver.common.by import By

# 1. 通过id定位
# 原理：根据元素的id属性值定位（id在页面中通常唯一，定位效率高，优先使用）
# 旧方法（已过时）：element = browser.find_element_by_id('su')
# 新方法：
# from selenium.webdriver.common.by import By
# element = browser.find_element(By.ID, 'su')  # 'su'为目标元素的id属性值
# 适用场景：元素有唯一id属性时（如百度搜索框的id通常为'kw'）

# 2. 通过name定位
# 原理：根据元素的name属性值定位（name可能重复，适用于一组同类型元素）
# 旧方法（已过时）：
#   element = browser.find_element_by_name('wd')      # 单个元素
#   elements = browser.find_elements_by_name('wd')    # 多个元素（返回列表）
# 新方法：
#   single_element = browser.find_element(By.NAME, 'wd')      # 返回第一个匹配的元素
#   multiple_elements = browser.find_elements(By.NAME, 'wd')  # 返回所有匹配的元素（列表）
# 适用场景：元素有name属性且需批量定位时（如表单中的多个输入框可能共用一个name）

# 3. 通过xpath定位
# 原理：基于XML路径语法，通过元素的层级关系、属性等定位（灵活性最高，可定位复杂结构元素）
# 旧方法（已过时）：
#   element = browser.find_element_by_xpath('//input[@id="su"]')
#   elements = browser.find_elements_by_xpath('//input[@type="text"]')
# 新方法：
#   single_element = browser.find_element(By.XPATH, '//input[@id="su"]')      # 单个元素
#   multiple_elements = browser.find_elements(By.XPATH, '//input[@type="text"]')  # 多个元素
# 说明：xpath表达式格式：//标签名[@属性="值"]，//表示从根节点开始搜索，@用于指定属性
# 适用场景：元素无id/name，或需通过层级关系（如父子、兄弟节点）定位时

# 4. 通过tag name定位
# 原理：根据HTML标签名定位（标签名重复率高，通常用于定位同类标签的集合）
# 旧方法（已过时）：
#   element = browser.find_element_by_tag_name('input')   # 第一个input标签
#   elements = browser.find_elements_by_tag_name('input') # 所有input标签
# 新方法：
#   single_element = browser.find_element(By.TAG_NAME, 'input')
#   multiple_elements = browser.find_elements(By.TAG_NAME, 'input')
# 适用场景：需获取页面中所有同类型标签时（如获取所有<div>标签、<a>标签）

# 5. 通过CSS选择器定位
# 原理：基于CSS语法定位元素（效率高于xpath，语法简洁）
# 旧方法（已过时）：
#   element = browser.find_element_by_css_selector('#kw')        # #表示id选择器
#   elements = browser.find_elements_by_css_selector('.cls')[0]  # .表示类选择器
# 新方法：
#   single_element = browser.find_element(By.CSS_SELECTOR, '#kw')      # 通过id选择器（#kw对应id="kw"）
#   multiple_elements = browser.find_elements(By.CSS_SELECTOR, '.cls') # 通过类选择器（.cls对应class="cls"）
# 常用语法：
#   #id（id选择器）、.class（类选择器）、标签名（标签选择器）、[属性=值]（属性选择器）
# 适用场景：熟悉CSS语法时，优先于xpath使用（性能更优）

# 6. 通过链接文本定位
# 原理：根据<a>标签的文本内容定位（专门用于定位链接元素）
# 旧方法（已过时）：
#   element = browser.find_element_by_link_text('新闻')  # 精确匹配文本
#   element = browser.find_element_by_partial_link_text('新')  # 模糊匹配
# 新方法：
#   exact_match = browser.find_element(By.LINK_TEXT, '新闻')            # 精确匹配链接文本
#   partial_match = browser.find_element(By.PARTIAL_LINK_TEXT, '新')   # 模糊匹配（包含指定文本）
# 适用场景：定位<a>标签的链接（如页面中的"新闻"、"登录"等链接）

# =========================
# 4.2 访问元素信息（概念）
# =========================

# 1. 获取元素属性
# 方法：element.get_attribute('属性名')  # 返回指定属性的值
# 示例：
#   element = browser.find_element(By.ID, 'su')
#   class_value = element.get_attribute('class')  # 获取元素的class属性值
#   href_value = element.get_attribute('href')    # 若元素是链接，获取href属性值

# 2. 获取元素文本内容
# 方法：element.text  # 返回元素可见的文本（不包含HTML标签）
# 示例：
#   link = browser.find_element(By.LINK_TEXT, '新闻')
#   link_text = link.text  # 获取链接的文本内容（如'新闻'）

# 3. 获取元素id（Selenium内部id）
# 方法：element.id  # 返回Selenium内部为元素分配的唯一标识（非HTML的id属性）
# 示例：
#   element = browser.find_element(By.ID, 'kw')
#   element_id = element.id  # 用于日志或调试，区分不同元素

# 4. 获取元素标签名
# 方法：element.tag_name  # 返回元素的HTML标签名（小写）
# 示例：
#   input_element = browser.find_element(By.TAG_NAME, 'input')
#   tag = input_element.tag_name  # 返回 'input'
import sys
import time

# 导入selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# 确保系统默认编码正确（打印中文不乱码）
sys.stdout.reconfigure(encoding='utf-8')

# 创建浏览器操作对象

driver_path = 'chromedriver.exe'

# 创建Service对象，指定驱动路径
service = Service(executable_path=driver_path)

# 初始化浏览器，传入service参数
browser = webdriver.Chrome(service=service)

url = 'https://www.baidu.com/'

browser.get(url)

button=browser.find_elements(by=By.ID,value='chat-submit-button')
print(button)
 

input()# 防止闪退
