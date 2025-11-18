# -------------------------- Selenium核心交互操作笔记 --------------------------
# 1. 元素点击操作：click()
# 功能：模拟鼠标左键点击网页中的指定元素（如按钮、超链接、复选框、单选框等可交互元素）
# 适用场景：触发元素关联的事件（如提交表单、跳转页面、展开下拉菜单等）
# 注意：使用前需先通过定位器（如find_element_by_id、find_element_by_xpath等）定位到目标元素

# 2. 输入内容操作：send_keys()
# 功能：向网页中的输入框（input标签）、文本域（textarea标签）等可输入元素中传入指定内容
# 适用场景：模拟用户输入文字、数字、符号，或传入快捷键（如Keys.ENTER表示回车）
# 注意：输入前建议先通过clear()方法清空输入框原有内容，避免内容叠加

# 3. 浏览器后退操作：browser.back()
# 功能：模拟浏览器左上角的“后退”按钮，返回上一个访问过的页面
# 适用场景：页面跳转后需返回之前页面继续操作（如提交表单失败后返回表单页修改）
# 注意：仅在浏览器有历史访问记录时有效，无历史记录时调用无反应

# 4. 浏览器前进操作：browser.forward()
# 功能：模拟浏览器左上角的“前进”按钮，跳转到后退之前的页面
# 适用场景：执行back()操作后，需重新回到之前跳转后的页面
# 注意：仅在执行过back()操作后有效，未执行后退时调用无反应

# 5. 模拟JS滚动操作
# 功能：通过执行JavaScript代码，控制网页滚动条的位置，实现页面滚动效果
# 适用场景：页面内容过长需滚动到指定位置（如底部加载更多数据、定位到页面底部版权信息等）
# 代码示例：js = 'document.documentElement.scrollTop=100000'  # scrollTop值越大，滚动越靠下（100000通常对应页面底部）
#          browser.execute_script(js)  # 执行上述JS代码，实现页面滚动
# 扩展：可通过修改scrollTop的值控制滚动距离，scrollTop=0表示滚动到页面顶部

# 6. 获取网页源代码：browser.page_source
# 功能：获取当前浏览器加载页面的完整HTML源代码（包含DOM结构、标签、属性等）
# 适用场景：后续解析页面数据（如提取商品价格、新闻内容等）、验证页面元素是否存在
# 注意：获取的是当前页面渲染后的源代码，动态加载的内容需等待加载完成后再获取

# 7. 退出浏览器操作：browser.quit()
# 功能：关闭当前浏览器所有窗口，并终止Chrome驱动进程，释放系统资源
# 适用场景：自动化任务执行完成后，彻底关闭浏览器，避免资源占用
# 区别：与browser.close()的区别是，close()仅关闭当前聚焦的窗口，quit()关闭所有窗口并终止驱动进程，建议任务结束时优先使用quit()

import time
# 导入selenium相关模块
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# 确保系统默认编码正确
import sys
sys.stdout.reconfigure(encoding='utf-8')

# 创建浏览器操作对象
driver_path = 'chromedriver.exe'  # 替换为你的chromedriver实际路径
service = Service(executable_path=driver_path)
browser = webdriver.Chrome(service=service)

try:
    # 1. 先打开豆瓣电影排行榜首页
    browser.get('https://movie.douban.com/chart')
    time.sleep(3)  # 等待排行榜页面完全加载

    # 2. 定位“剧情”按钮（通过链接文本定位，对应HTML中的<a>标签文本）
    drama_button = browser.find_element(By.LINK_TEXT, '剧情')
    # 点击剧情按钮，进入剧情分类排行榜
    drama_button.click()
    time.sleep(3)  # 等待剧情分类页面加载完成

    # 3. 滑到底部（模仿示例代码的JS滚动方式）
    js_bottom = 'document.documentElement.scrollTop=100000'  # 足够大的数值确保滑至底部
    browser.execute_script(js_bottom)
    time.sleep(2)  # 等待滚动动作完成

    print("操作完成：已打开排行榜→点击剧情→滑到底部")
finally:
    # 防止闪退（按回车关闭浏览器）
    input("按回车键关闭浏览器...")
    # 关闭浏览器及相关进程
    browser.quit()