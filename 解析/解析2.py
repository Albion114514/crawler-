import urllib.request
import urllib.parse
import sys
import json
import time
from lxml import etree

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

# 例，使用handler获取百度源码

# url = 'https://www.baidu.com/s?wd={query}'
url = 'https://www.baidu.com'
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/142.0.0.0 "
                  "Safari/537.36",
    # "query": "shangguigu"
}

request = urllib.request.Request(url=url, headers=headers)

# 获取handler对象
handler = urllib.request.HTTPSHandler()

# 获取opener对象
opener = urllib.request.build_opener(handler)

# 调用open方法
response = opener.open(request)

content = response.read().decode('utf-8')

# print(f"响应状态码: {response.getcode()}")
print()
# print(content)

tree = etree.HTML(content)

result = tree.xpath('//*[@id="chat-submit-button"]')
result_text = tree.xpath('//*[@id="chat-submit-button"]/text()')
print(result)
print(result_text)
