import urllib.request
import urllib.parse
import sys
import json
import gzip  # 用于处理gzip压缩的响应
from io import BytesIO

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

url = 'https://www.mcdonalds.com.cn/ajaxs/get_vote'

# 补充完整请求头（根据提供的信息）
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "accept": "text/html, */*; q=0.01",
    "accept-encoding": "gzip, deflate, br, zstd",
    "accept-language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
    "connection": "keep-alive",
    "host": "www.mcdonalds.com.cn",
    "origin": "https://www.mcdonalds.com.cn",
    "referer": "https://www.mcdonalds.com.cn/top/map",
    "sec-ch-ua": '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "x-requested-with": "XMLHttpRequest"  # 关键的AJAX请求标识
}

# 创建POST请求（该接口content-length为0，无需提交数据）
request = urllib.request.Request(
    url=url,
    headers=headers,
    method='POST'  # 明确指定POST方法
)

try:
    response = urllib.request.urlopen(request)

    # 处理gzip压缩的响应内容
    content_encoding = response.getheader('Content-Encoding')
    if content_encoding == 'gzip':
        # 解压gzip数据
        buffer = BytesIO(response.read())
        with gzip.GzipFile(fileobj=buffer) as f:
            content = f.read().decode('utf-8')
    else:
        content = response.read().decode('utf-8')

    print(f"响应状态码: {response.getcode()}")
    print("\n解析后的JSON数据:")
    data = json.loads(content)
    print(json.dumps(data, indent=2, ensure_ascii=False))  # 格式化输出JSON
    print("\n原始响应内容:")
    print(content)

except Exception as e:
    print(f"请求出错: {e}")