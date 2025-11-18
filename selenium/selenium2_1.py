# =========================
# 下面是真实可运行的脚本部分
# 以京东首页为例演示各种定位方式
# =========================

import sys
import time
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 导入selenium
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# 确保系统默认编码正确（打印中文不乱码）
sys.stdout.reconfigure(encoding='utf-8')


def main():
    # 1. 启动浏览器
    driver_path = 'chromedriver.exe'   # 按需修改为你自己的 chromedriver 路径
    service = Service(executable_path=driver_path)
    browser = webdriver.Chrome(service=service)

    try:
        # 2. 打开京东首页
        url = 'https://www.jd.com/'
        browser.get(url)
        browser.maximize_window()
        time.sleep(2)  # 简单等待页面加载（正式项目建议用显式等待 WebDriverWait）

        print('=== 例1：通过 ID 定位“全部频道” ===')
        # 根据给出的 HTML 片段，顶部有：<div id="allList" class="all-list">全部频道</div>
        # 通过 ID 直接定位
        all_list_div = browser.find_element(By.ID, 'allList')
        print('文本内容:', all_list_div.text)
        print('class 属性:', all_list_div.get_attribute('class'))
        print('标签名:', all_list_div.tag_name)
        print('Selenium 内部元素 id:', all_list_div.id)
        print('-' * 50)

        print('=== 例2：通过 CSS 选择器定位“公共采购”导航链接 ===')
        # HTML 片段类似：
        # <a class="navitems-lk" aria-label="公共采购" href="https://g.jd.com/">
        gonggong_caigou = browser.find_element(
            By.CSS_SELECTOR,
            'a.navitems-lk[aria-label="公共采购"]'
        )
        print('链接文本（.text）:', gonggong_caigou.text)
        print('href 属性:', gonggong_caigou.get_attribute('href'))
        print('aria-label 属性:', gonggong_caigou.get_attribute('aria-label'))
        print('-' * 50)

        print('=== 例3：通过 XPATH 定位一个商品卡片标题 ===')

        try:
            # 先往下滚一点，让“为你推荐/商品流”这些区域有机会加载出来
            browser.execute_script("window.scrollTo(0, 1200);")
            time.sleep(1)

            # 显式等待，直到出现我们要找的那个元素（最多等 10 秒）
            product_title = WebDriverWait(browser, 10).until(
                EC.presence_of_element_located(
                    (
                        By.XPATH,
                        "//li[contains(@class,'more2_item_good')]"
                        "//p[contains(@class,'more2_info_name')]"
                    )
                )
            )

            print('商品标题文本（前50个字符）:', product_title.text[:50])
            print('所在标签名:', product_title.tag_name)
        except TimeoutException:
            print('【例3】10 秒内没等到商品卡片区域，可能当前首页布局改了，跳过这个例子。')
        except NoSuchElementException:
            print('【例3】页面里找不到匹配 XPath 的商品卡片元素，跳过这个例子。')

        print('-' * 50)

        print('=== 例4：通过链接文本 / 部分链接文本定位“京东钱包” ===')
        # 页脚片段：
        # <a href="https://www.jdpay.com/" ...>京东钱包</a>
        # 1）精确匹配（如果报错就可以改用 PARTIAL_LINK_TEXT）
        try:
            jdpay_link = browser.find_element(By.LINK_TEXT, '京东钱包')
        except Exception:
            # 某些情况下文本可能包含空白或换行，示例中演示如何兜底
            jdpay_link = browser.find_element(By.PARTIAL_LINK_TEXT, '京东钱包')

        print('链接文本:', jdpay_link.text)
        print('href 属性:', jdpay_link.get_attribute('href'))
        print('-' * 50)

        print('=== 例5：通过标签名(tag name)获取多个 <a> 标签 ===')
        links = browser.find_elements(By.TAG_NAME, 'a')
        print('页面上 <a> 标签总数:', len(links))
        print('前 5 个链接的 href：')
        for i, link in enumerate(links[:5], start=1):
            print(f'{i}.', link.get_attribute('href'))
        print('-' * 50)

        print('=== 例6：综合运用 CSS / XPATH / 属性定位其他元素（可自行扩展）===')
        # 你可以在这里继续根据 jd.txt 的 outerHTML 练习：
        #   - 某个分类导航：如 aria-label="电脑馆" 的导航项
        #   - 某个品牌 logo：class="cate_brand_lk" 之类
        #   - 某个具体商品卡片（根据 data-id、title、aria-label 等属性）
        #
        # 示例：再找一个“电脑馆”导航（如果存在）
        try:
            computer_nav = browser.find_element(
                By.CSS_SELECTOR,
                'a.navitems-lk[aria-label="电脑馆"]'
            )
            print('电脑馆链接文本:', computer_nav.text)
            print('电脑馆链接 href:', computer_nav.get_attribute('href'))
        except Exception as e:
            print('电脑馆导航元素未找到，可能当前首页布局不同:', e)

        print('\n脚本运行结束，可以在上面的输出中对照笔记理解各种定位方式。')

        # 暂停几秒方便肉眼观察浏览器
        time.sleep(5)

    finally:
        # 关闭浏览器
        input('脚本已执行完毕，按回车键关闭浏览器并退出...')
        browser.quit()


if __name__ == '__main__':
    main()
