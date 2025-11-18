# Selenium元素定位及元素信息访问笔记
# 核心作用：Selenium操控浏览器的本质是通过定位页面中的元素（如输入框、按钮等），
# 进而对元素执行操作（点击、输入文本、获取信息等）。因此，精准定位元素 + 理解元素信息，是写脚本的基础。

# 本文件既是“笔记”，也是一个可以直接运行的小脚本（以京东商品列表页为例）。


# =========================
# 4.1 元素定位方法（概念）
# =========================
# Selenium提供了多种元素定位方式，需根据页面结构和元素特征选择合适的方法。
# 注意：Selenium 4.x版本后，以下旧方法（find_element_by_xxx）已被移除，
# 推荐使用新方法：find_element(By.XXX, '定位表达式')
# 需导入：
#   from selenium.webdriver.common.by import By
#
# 1. 通过id定位
# 原理：根据元素的id属性值定位（id在页面中通常唯一，定位效率高，优先使用）
# 旧方法（已过时）：element = browser.find_element_by_id('su')
# 新方法：
#   element = browser.find_element(By.ID, 'su')  # 'su'为目标元素的id属性值
# 适用场景：元素有唯一id属性时（如搜索框等）

# 2. 通过name定位
# 原理：根据元素的name属性值定位（name可能重复，适用于一组同类型元素）
# 新方法：
#   single_element = browser.find_element(By.NAME, 'wd')      # 返回第一个匹配的元素
#   multiple_elements = browser.find_elements(By.NAME, 'wd')  # 返回所有匹配的元素（列表）

# 3. 通过xpath定位
# 原理：基于XML路径语法，通过元素的层级关系、属性等定位（灵活性最高，可定位复杂结构元素）
# 新方法：
#   single_element = browser.find_element(By.XPATH, '//input[@id="su"]')
#   multiple_elements = browser.find_elements(By.XPATH, '//input[@type="text"]')
# 说明：xpath表达式格式：//标签名[@属性="值"]，//表示从根节点开始搜索，@用于指定属性

# 4. 通过tag name定位
# 原理：根据HTML标签名定位（标签名重复率高，通常用于定位同类标签的集合）
# 新方法：
#   single_element = browser.find_element(By.TAG_NAME, 'input')
#   multiple_elements = browser.find_elements(By.TAG_NAME, 'input')

# 5. 通过CSS选择器定位
# 原理：基于CSS语法定位元素（效率高于xpath，语法简洁）
# 新方法：
#   single_element = browser.find_element(By.CSS_SELECTOR, '#kw')      # 通过id选择器（#kw）
#   multiple_elements = browser.find_elements(By.CSS_SELECTOR, '.cls') # 通过类选择器（.cls）
# 常用语法：
#   #id（id选择器）、.class（类选择器）、标签名（标签选择器）、[属性=值]（属性选择器）

# 6. 通过链接文本定位
# 原理：根据<a>标签的文本内容定位（专门用于定位链接元素）
# 新方法：
#   exact_match   = browser.find_element(By.LINK_TEXT, '新闻')          # 精确匹配
#   partial_match = browser.find_element(By.PARTIAL_LINK_TEXT, '新')   # 包含“新”的链接


# =========================
# 4.2 访问元素信息（更完整的概念笔记）
# =========================
#
# 一旦通过各种方式拿到 WebElement 对象，就可以读取各种“元素信息”。
# 常用的几大类：属性、文本、状态、尺寸/位置、截图等。

# 1. 获取元素属性
# 方法：
#   element.get_attribute('属性名')
# 作用：返回 HTML 属性的值（src、href、title、aria-label、data-xxx 等）
# 示例：
#   a_tag = browser.find_element(By.CSS_SELECTOR, 'a.more2_lk')
#   href_value  = a_tag.get_attribute('href')
#   title_value = a_tag.get_attribute('title')
#   aria_value  = a_tag.get_attribute('aria-label')
#
# 小提示：
#   - get_attribute() 会返回“浏览器计算后的值”（比如 checked 会变 True/False 等）
#   - Selenium 4 还提供 get_dom_attribute()，更偏向原始 DOM 值

# 2. 获取元素文本内容
# 方法：
#   element.text
# 作用：返回元素“可见的文本”，不包含标签，只取页面上看得到的那部分。
# 示例：
#   name_p = browser.find_element(By.CSS_SELECTOR, 'p.more2_info_name')
#   name_text = name_p.text
#
# 对比：
#   - element.text            → 用户看到的文本（会受CSS隐藏等影响）
#   - element.get_attribute('textContent') → DOM 中的全部文本（包括不可见的）

# 3. 获取元素标签名 / 内部id（Selenium自己的id）
#   element.tag_name   → 返回元素的HTML标签名（小写，如 'a'、'div'、'span'）
#   element.id         → Selenium 为这个元素生成的内部唯一标识（调试、日志时偶尔会用）

# 4. 获取元素尺寸和位置
#   element.size      → 返回 {'height': xx, 'width': xx}
#   element.location  → 返回 {'x': xx, 'y': xx}
#   element.rect      → 综合信息 {'x':.., 'y':.., 'height':.., 'width':..}
# 场景：有时需要判断元素是否超出可视区域、对齐情况、截图裁剪等。

# 5. 获取元素的状态：是否可见/可用/选中
#   element.is_displayed() → 元素是否在页面中“可见”
#   element.is_enabled()   → 元素是否可用（比如按钮是否被禁用）
#   element.is_selected()  → 单选框/复选框/下拉选项是否被选中
# 场景：写自动化测试时，经常先判断这些状态再进行点击/输入操作。

# 6. 元素截图
#   element.screenshot('xxx.png')         → 直接截成文件
#   element.screenshot_as_png             → 得到二进制数据（可以自己保存/处理）
# 场景：调试定位问题、保存某个商品卡片/模块的截图。

# 总结：
#   “定位”解决的是——我找到谁？
#   “元素信息”解决的是——我从这个元素上能读到什么？（属性 / 文本 / 状态 / 位置 等）
#   二者结合起来，就可以又准又稳地写出各种爬虫脚本与自动化脚本。


# =========================
# 下面：根据 jd.txt 的 DOM 结构写几个元素信息的示例
# 商品结构大致形如：li.more2_item_good → a.more2_lk → p.more2_info_name / 价格 / 销量
# =========================

import sys
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# 确保控制台输出中文不乱码
sys.stdout.reconfigure(encoding='utf-8')


# === 创建浏览器对象 ===
driver_path = 'chromedriver.exe'  # 按你的实际路径调整
service = Service(executable_path=driver_path)
browser = webdriver.Chrome(service=service)

# 这里随便选一个和你 jd.txt 类似的搜索结果页关键字，
# 你也可以换成你抓取 jd.txt 时实际访问的 URL
url = 'https://search.jd.com/Search?keyword=联想拯救者R9000P%202025补贴'
browser.get(url)
browser.maximize_window()

wait = WebDriverWait(browser, 10)

print('=== 示例1：第一个商品卡片的基本属性（href / title / aria-label / 文本） ===')
try:
    # jd.txt 里的结构大致是：
    # <li class="more2_item more2_item_good ...">
    #   <a class="more2_lk" href="//item.jd.com/1015....html" title="xxx" aria-label="xxx">
    first_card_link = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'li.more2_item_good a.more2_lk')
        )
    )

    # 访问元素属性
    href_value = first_card_link.get_attribute('href')
    title_value = first_card_link.get_attribute('title')
    aria_value = first_card_link.get_attribute('aria-label')

    # 访问内部的标题文本：p.more2_info_name
    name_p = first_card_link.find_element(By.CSS_SELECTOR, 'p.more2_info_name')

    print('标签名 tag_name:', first_card_link.tag_name)
    print('商品链接 href  :', href_value)
    print('title 属性     :', title_value)
    print('aria-label 属性:', aria_value[:40], '...')  # 太长了截一部分
    print('标题文本 text  :', name_p.text[:40], '...')
    print('-' * 60)

except TimeoutException:
    print('示例1：10秒内没有找到商品卡片，可能页面结构与 jd.txt 不一致。')
    print('-' * 60)


print('=== 示例2：商品价格和销量信息（元素文本 + 属性） ===')
try:
    # 仍然复用上面第一个 li.more2_item_good，只是换不同子节点
    first_card_li = browser.find_element(By.CSS_SELECTOR, 'li.more2_item_good')

    # 价格结构大致是：
    # <div class="more2_info_price ...">
    #   <div class="mod_price"><i>¥</i>
    #     <span class="more2_info_price_txt">9688.
    #        <span class="more2_info_price_txt-decimal">00</span>
    #     </span>
    price_span = first_card_li.find_element(By.CSS_SELECTOR, 'span.more2_info_price_txt')
    price_decimal = price_span.find_element(By.CSS_SELECTOR, 'span.more2_info_price_txt-decimal')

    # 销量结构类似：
    # <span class="more2_extra_price_txt">销量2万+</span>
    sales_span = first_card_li.find_element(By.CSS_SELECTOR, 'span.more2_extra_price_txt')

    # 组合出完整价格
    full_price = price_span.text.replace(price_decimal.text, '') + price_decimal.text

    print('价格主文本      :', price_span.text)
    print('价格小数部分    :', price_decimal.text)
    print('组合后的价格    :', full_price)
    print('销量信息 text   :', sales_span.text)
    print('-' * 60)

except NoSuchElementException:
    print('示例2：根据 jd.txt 推出的价格 / 销量结构在当前页未找到，可能 JD 改版了。')
    print('-' * 60)


print('=== 示例3：商品卡片的尺寸/位置 + 显示状态 ===')
try:
    first_card_li = browser.find_element(By.CSS_SELECTOR, 'li.more2_item_good')

    print('size      :', first_card_li.size)       # {'height': ..., 'width': ...}
    print('location  :', first_card_li.location)   # {'x': ..., 'y': ...}
    print('rect      :', first_card_li.rect)       # 综合信息
    print('是否可见 is_displayed():', first_card_li.is_displayed())
    print('-' * 60)

except NoSuchElementException:
    print('示例3：找不到 li.more2_item_good，无法演示尺寸和位置。')
    print('-' * 60)


print('=== 示例4：商品标记 / 标签文案（首购礼金 / 国家补贴等） ===')
try:
    # jd.txt 中类似：
    # <i class="more2_tail_tag" ...>首购礼金400元</i>
    # 或  "国家补贴 | 最高减¥500"
    tag_els = browser.find_elements(By.CSS_SELECTOR, 'li.more2_item_good i.more2_tail_tag')

    print('共找到标签元素数量:', len(tag_els))
    for idx, tag_el in enumerate(tag_els[:5], start=1):
        print(f'  标签{idx} 文本:', tag_el.text)

    print('-' * 60)

except Exception as e:
    print('示例4：查找标签元素时出错：', e)
    print('-' * 60)


print('=== 所有示例执行完毕，按回车关闭浏览器 ===')
input()  # 防止闪退，方便你慢慢看浏览器和控制台输出
browser.quit()
