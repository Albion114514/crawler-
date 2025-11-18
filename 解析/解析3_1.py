from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import os
import requests

# 替换为你的 chromedriver.exe 实际路径
driver_path = r"D:\chromedriver-win64\chromedriver.exe"
service = Service(driver_path)
driver = webdriver.Chrome(service=service)
class Huaban():

    # 获取图片url并存到列表urls_list
    def get_picture_url(self, content):
        global path
        path = r"C:\nice_try\PY2026\爬虫学习\解析\解析3" + '\\' + content
        # 保存图片到磁盘文件夹 file_path中，默认为当前脚本运行目录下的文件夹
        if not os.path.exists(path):
            os.makedirs(path)
        url = "http://huaban.com"
        
        # 使用Chrome浏览器模拟打开网页
        chrome_options = Options()
        chrome_options.add_argument('--headless')  # 无头模式，类似PhantomJS
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--window-size=1920,1080')
        
        try:
            driver = webdriver.Chrome(options=chrome_options)
        except Exception as e:
            print(f"Chrome浏览器启动失败: {e}")
            print("请确保已安装Chrome浏览器和对应版本的ChromeDriver")
            return
        
        # 设置全屏
        driver.maximize_window()
        driver.get(url)
        time.sleep(8)

        # 点击登录、呼起登录窗口
        try:
            login_button = driver.find_element(By.XPATH, '//a[@class="login btn wbtn"]')
            login_button.click()
            print("登录按钮点击成功")
        except Exception as e:
            print(f"点击登录按钮失败: {e}")
        
        time.sleep(3)
        
        # 输入用户名
        try:
            email_input = driver.find_element(By.XPATH, '//input[@name="email"]')
            email_input.send_keys('花瓣账号')
            print('用户名输入成功!')
        except Exception as e:
            print(f'用户名输入失败: {e}')
        time.sleep(3)
        
        # 输入密码
        try:
            password_input = driver.find_element(By.XPATH, '//input[@name="password"]')
            password_input.send_keys('账号密码')
            print('密码输入成功!')
        except Exception as e:
            print(f'密码输入失败: {e}')
        time.sleep(3)
        
        # 点击登录
        try:
            login_submit = driver.find_element(By.XPATH, '//a[@class="btn btn18 rbtn"]')
            login_submit.click()
            print('登录点击成功!')
        except Exception as e:
            print(f'登录点击失败: {e}')
        time.sleep(3)
        
        # 搜索图片
        try:
            search_input = driver.find_element(By.XPATH, '//input[@placeholder="搜索你喜欢的"]')
            search_input.send_keys(content)
            search_button = driver.find_element(By.XPATH, '//form[@id="search_form"]/a')
            search_button.click()
            print('搜索成功!')
        except Exception as e:
            print(f'搜索失败: {e}')
        
        time.sleep(5)
        i = 0
        page = 1
        global name
        global store_path
        global urls_list
        urls_list = []
        
        # 获取图片的总数
        try:
            pictures_count_element = driver.find_element(By.XPATH, '//a[@class="selected"]/i')
            pictures_count = pictures_count_element.text
            print(f"图片总数: {pictures_count}")
            pages = int(int(pictures_count) / 20) + 1
            print(f"预计页数: {pages}")
        except Exception as e:
            print(f"获取图片数量失败: {e}")
            pages = 3  # 默认爬取3页
        
        # 匹配到图片url所在的元素
        try:
            url_elements = driver.find_elements(By.XPATH, '//span[@class="stop"]/../img')
            # 遍历图片元素的列表获取图片的url
            for url_element in url_elements:
                picture_url = url_element.get_attribute("src")
                if picture_url and picture_url.endswith('fw/236'):
                    picture_url = picture_url[:-3] + "658"
                    # 防止获取重复的图片url
                    if picture_url not in urls_list:
                        urls_list.append(picture_url)
        except Exception as e:
            print(f"获取图片URL失败: {e}")
        
        while page <= pages:
            while len(urls_list) < 20 * page:
                driver.execute_script("window.scrollBy(0,1000)")
                time.sleep(3)
                try:
                    url_elements = driver.find_elements(By.XPATH, '//span[@class="stop"]/../img')
                    for url_element in url_elements:
                        picture_url = url_element.get_attribute("src")
                        if picture_url and picture_url.endswith('fw/236'):
                            picture_url = picture_url[:-3] + "658"
                            if picture_url not in urls_list:
                                urls_list.append(picture_url)
                except Exception as e:
                    print(f"滚动获取图片URL失败: {e}")
                    break
            
            print(f"第{page}页，共{len(urls_list)}张图片")

            for download_url in urls_list[20 * (page - 1):20 * page]:
                i += 1
                name = content + "_" + str(i)
                store_path = name + '.jpg'
                self.store(download_url)
            page += 1
        
        # 最后一页
        print(f"最后一页，共{len(urls_list)}张图片")

        for download_url in urls_list[20 * (page - 1):]:
            i += 1
            name = content + "_" + str(i)
            store_path = name + '.jpg'
            self.store(download_url)
        
        driver.quit()
        print(f"爬取完成，共获取{len(urls_list)}张图片")

    # 存储图片到本地
    def store(self, picture_url):
        try:
            picture = requests.get(picture_url, timeout=10)
            f = open(path + '\\' + store_path, 'wb')
            f.write(picture.content)
            f.close()
            print('正在保存图片：' + picture_url)
            print('文件：' + name)
        except Exception as e:
            print(f'保存图片失败: {picture_url}, 错误: {e}')


if __name__ == "__main__":
    content = '迪丽热巴'
    huaban = Huaban()
    huaban.get_picture_url(content)
