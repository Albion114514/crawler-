# 为什么要学习Handler？
# 1. urllib.request.urlopen(url)的局限性：
#    该方法无法直接定制请求头（Headers），只能使用默认的请求头信息，
#    对于需要自定义请求头的场景（如模拟浏览器、携带认证信息等）支持不足

# 2. urllib.request.Request的改进：
#    使用Request对象（urllib.request.Request(url, headers, data)）可以手动定制请求头，
#    一定程度上解决了urlopen的局限性，满足基础的请求定制需求

# 3. Handler的必要性：
#    随着业务逻辑复杂化，Request对象的定制能力已无法满足需求。
#    例如：动态处理Cookie（如登录状态维持）、使用代理IP等高级需求，
#    无法通过Request对象直接实现，而Handler正是为解决这些高级场景设计的，
#    它能提供更灵活、更强大的请求定制能力，支持复杂网络请求的处理

import urllib.request
import urllib.parse
import sys
import json
import time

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

print(f"响应状态码: {response.getcode()}")
print()
print(content)
