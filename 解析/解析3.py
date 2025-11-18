# ----------------------------------------------------------------
# 爬取花瓣网搜索图片 - 动态API版
#
# 改写自Selenium版本，使用requests直接调用API
#
# 知识点：
# 1. 使用 requests 库来发送网络请求
# 2. 如何携带 headers (特别是 Cookie 和 Authorization) 来模拟登录
# 3. 如何分析和请求搜索API
# 4. 如何解析 JSON 数据
# 5. 如何下载图片并保存到本地
# ----------------------------------------------------------------

import requests
import json
import time
import os


class HuabanSpider:

    def __init__(self):
        # 基础配置
        self.SEARCH_URL = 'https://huaban.com/search/'
        self.API_URL = 'https://huaban.com/search/'

        # 存放图片的文件夹
        self.SAVE_DIRECTORY = r'C:\nice_try\PY2026\爬虫学习\解析\解析3'

        # 请求头
        self.HEADERS = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Referer': 'https://huaban.com/',

            # 关键！从浏览器复制完整的Authorization和Cookie
            'Authorization': 'Bearer eyJ0eXAiOiJqd3QiLCJhbGciOiJIUzI1NiJ9'
                             '.eyJpc3MiOiJ1bXMiLCJzdWIiOjY2NTU5NDI2NSwiYXVkIjoiaHVhYmFuIiwiZXhwIjoxNzYzNTQzOTg2LCJ1Y2lkIjoiOTAzNDUwNDY3OTA1OTYwODU4OCIsImp0aSI6IjFxaTQ2bml6YXoiLCJoYl9pZCI6IjM3MzAzMzAxIn0.e7aBbOW92KdtuczDnRr3pZCTEXk6DI7Pi6ReS8BUuG4',

            'Cookie': 'user_device_id=a04d9702f558422aa28b44a8e521ba64; fd_id=d330877f14a74e3140ff4689c9db1794; '
                      'user_device_id_timestamp=1763284773483; Hm_lvt_d4a0e7c3cd16eb58a65472f40e7ee543=1760753158,'
                      '1763284774; HMACCOUNT=D6DCC6742D815A62; locale=en-us; '
                      'token.prod'
                      '=eyJ1c2VyX2lkIjo2NjU1OTQyNjUsImh1YWJhbl9pZCI6MzczMDMzMDEsInVzZXIiOjY2NTU5NDI2NSwiYWNjZXNzX3Rva2VuIjoiZXlKMGVYQWlPaUpxZDNRaUxDSmhiR2NpT2lKSVV6STFOaUo5LmV5SnBjM01pT2lKMWJYTWlMQ0p6ZFdJaU9qWTJOVFU1TkRJMk5Td2lZWFZrSWpvaWFIVmhZbUZ1SWl3aVpYaHdJam94TnpZek5UUXpPVGcyTENKMVkybGtJam9pT1RBek5EVXdORFkzT1RBMU9UWXdPRFU0T0NJc0ltcDBhU0k2SWpGeGFUUTJibWw2WVhvaUxDSm9ZbDlwWkNJNklqTTNNekF6TXpBeEluMC5lN2FCYk9XOTJLZHRY3pEblJyM3BaQ1VGs2REk3UGk2UmVTOEJVdUc0IiwicmVmcmVzaF90b2tlbiI6ImU3aEJpYmRzVFpteUZGeTM1QV9sa3ciLCJhY2Nlc3NfdG9rZW5fZXhwaXJlc19hdCI6IjIwMjUtMTEtMTlUMDk6MTk6NDYuMDAwWiIsInJlZnJlc2hfdG9rZW5fZXhwaXJlc19hdCI6IjIwMjUtMTItMTZUMDk6MTk6NDYuNTkxWiIsImFjY2Vzc190b2tlbl9saWZlX3RpbWUiOjI1OTIwMCwicmVmcmVzaF90b2tlbl9saWZlX3RpbWUiOjI1OTIwMDAsInRpbWVzdGFtcCI6MTc2MzI4NDc4NjY3OSwibWVyZ2VkIjp0cnVlfQ==; token.prod.sig=ZqzCRtads4CZrloSIR1hJmu3BfVkfRp6YZW7w4bTYGQ; uid=37303301; Hm_lpvt_d4a0e7c3cd16eb58a65472f40e7ee543=1763284964',
        }

        # 用于存储图片URL列表
        self.urls_list = []

    def create_save_directory(self, content):
        """创建保存图片的目录"""
        path = os.path.join(self.SAVE_DIRECTORY, content)
        if not os.path.exists(path):
            os.makedirs(path)
        return path

    def search_images(self, content, pages=3):
        """
        搜索指定关键词的图片
        """
        print(f"--- 开始搜索: {content} ---")

        # 创建保存目录
        save_path = self.create_save_directory(content)

        # 初始化参数
        current_max = None
        total_images_downloaded = 0

        # 循环爬取设定的页数
        for page in range(pages):
            print(f"\n--- 正在爬取第 {page + 1} 页 ---")

            # 准备API请求参数
            params = {
                'q': content,  # 搜索关键词
                'category': 'illustration',  # 分类：插画
                'limit': 20,  # 每页数量
                'wfl': 1  # 未知参数，但观察到原网站有
            }

            # 添加max参数实现翻页
            if current_max:
                params['max'] = current_max

            try:
                # 发送搜索请求
                response = requests.get(self.API_URL, headers=self.HEADERS, params=params, timeout=10)

                # 检查请求是否成功
                if response.status_code != 200:
                    print(f"❗️ 请求失败，状态码: {response.status_code}")
                    print(f"❗️ 返回内容: {response.text}")
                    break

                # 解析JSON数据
                data = response.json()

                # 根据实际API返回结构获取图片列表
                # 花瓣网搜索API返回的数据结构可能包含在'pins'或'boards'中
                pins = data.get('pins', [])
                if not pins:
                    pins = data.get('boards', [])

                if not pins:
                    print("--- 没有找到图片数据，爬虫结束。 ---")
                    break

                print(f"  - 本页共获取到 {len(pins)} 张图片信息 -")

                # 遍历图片列表
                for pin in pins:
                    # 提取图片信息
                    pin_id = pin.get('pin_id') or pin.get('id')

                    # 获取图片key - 根据实际API返回结构调整
                    image_key = None
                    if 'file' in pin:
                        image_key = pin['file'].get('key')
                    elif 'images' in pin and pin['images']:
                        image_key = pin['images'][0].get('key')

                    if not image_key:
                        print(f"  - 警告: 找不到 pin_id={pin_id} 的图片key -")
                        continue

                    # 拼接图片URL - 使用658尺寸（中等大小）
                    image_url = f"https://hbimg.huaban.com/{image_key}_658"

                    # 添加到URL列表（去重）
                    if image_url not in self.urls_list:
                        self.urls_list.append(image_url)

                    # 下载图片
                    file_name = f"{content}_{pin_id}.jpg"
                    save_file_path = os.path.join(save_path, file_name)

                    if self.download_image(image_url, save_file_path):
                        total_images_downloaded += 1
                        print(f"  正在保存图片: {image_url}")
                        print(f"  文件: {content}_{pin_id}")

                # 更新max值用于翻页
                if pins:
                    current_max = pins[-1].get('pin_id') or pins[-1].get('id')
                    print(f"  - 更新max值为: {current_max} -")

                # 暂停一下，防止请求太快
                time.sleep(1)

            except requests.RequestException as e:
                print(f"❗️ 网络请求异常: {e}")
                break
            except json.JSONDecodeError:
                print("❗️ JSON解析失败，可能服务器返回了非JSON内容。")
                print(f"内容: {response.text}")
                break

        print(f"\n--- 爬虫结束！共下载 {total_images_downloaded} 张图片。 ---")
        return total_images_downloaded

    def download_image(self, image_url, save_path):
        """
        下载单张图片
        """
        try:
            response = requests.get(image_url, headers=self.HEADERS, stream=True, timeout=10)

            if response.status_code == 200:
                with open(save_path, 'wb') as f:
                    for chunk in response.iter_content(1024):
                        f.write(chunk)
                return True
            else:
                print(f"  ❌ 下载失败: {image_url} (状态码: {response.status_code})")
                return False

        except Exception as e:
            print(f"  ❗️ 下载异常: {image_url} (错误: {e})")
            return False

    def test_api(self):
        """测试API连接"""
        print("--- 测试API连接 ---")

        test_params = {
            'q': 'test',
            'type': 'pins',
            'limit': 5,
            'page': 1
        }

        try:
            response = requests.get(self.API_URL, headers=self.HEADERS, params=test_params, timeout=10)
            print(f"状态码: {response.status_code}")
            print(f"Content-Type: {response.headers.get('content-type', '')}")
            print(f"返回内容长度: {len(response.text)}")
            print(f"返回内容前100字符: {response.text[:100]}")

            if response.status_code == 200 and 'application/json' in response.headers.get('content-type', ''):
                try:
                    data = response.json()
                    print(f"JSON解析成功，数据结构: {list(data.keys())}")
                except json.JSONDecodeError as e:
                    print(f"JSON解析失败: {e}")
            else:
                print("API连接测试失败")

        except Exception as e:
            print(f"测试异常: {e}")

    def get_picture_url(self, content, pages=3):
        """
        获取图片URL列表（不下载）
        """
        print(f"--- 开始获取图片URL: {content} ---")

        # 初始化参数
        current_max = None
        self.urls_list = []

        for page in range(pages):
            print(f"正在获取第 {page + 1} 页URL...")

            params = {
                'q': content,
                'category': 'illustration',
                'limit': 20,
                'wfl': 1
            }

            if current_max:
                params['max'] = current_max

            try:
                response = requests.get(self.API_URL, headers=self.HEADERS, params=params, timeout=10)

                if response.status_code != 200:
                    break

                data = response.json()
                pins = data.get('pins', []) or data.get('boards', [])

                if not pins:
                    break

                for pin in pins:
                    pin_id = pin.get('pin_id') or pin.get('id')
                    image_key = None

                    if 'file' in pin:
                        image_key = pin['file'].get('key')
                    elif 'images' in pin and pin['images']:
                        image_key = pin['images'][0].get('key')

                    if image_key:
                        image_url = f"https://hbimg.huaban.com/{image_key}_658"
                        if image_url not in self.urls_list:
                            self.urls_list.append(image_url)

                if pins:
                    current_max = pins[-1].get('pin_id') or pins[-1].get('id')

                time.sleep(1)

            except Exception as e:
                print(f"获取URL异常: {e}")
                break

        print(f"共获取到 {len(self.urls_list)} 个图片URL")
        return self.urls_list


# 使用示例
if __name__ == "__main__":
    # ⚠️ 重要提示：请确保Authorization和Cookie有效

    spider = HuabanSpider()

    # 搜索并下载图片
    content = '迪丽热巴'
    spider.search_images(content, pages=3)

    # 或者只获取URL列表
    # urls = spider.get_picture_url(content, pages=3)
    # print(urls)

'''
C:\apps\pytorch\python.exe C:\nice_try\PY2026\爬虫学习\解析\解析3.py 
--- 开始搜索: 迪丽热巴 ---

--- 正在爬取第 1 页 ---
❗️ 网络请求异常: Expecting value: line 1 column 1 (char 0)

--- 爬虫结束！共下载 0 张图片。 ---

进程已结束，退出代码为 0
'''
