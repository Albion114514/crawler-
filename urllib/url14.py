import urllib.request
import sys
from urllib.error import URLError, HTTPError

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

url = 'https://cn.bing.com/search?q=%E6%9C%AC%E5%9C%B0ip%E6%9F%A5%E8%AF%A2&PC=U316&FORM=CHROMN'

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/142.0.0.0 "
                  "Safari/537.36"
}

# 修正代理格式：去掉制表符，用英文冒号分隔IP和端口
proxies = {
    'https': '180.121.103.44:20533'  # 关键修正：将IP和端口间的\t改为:
}

try:
    # 创建代理处理器
    proxy_handler = urllib.request.ProxyHandler(proxies=proxies)
    # 构建opener
    opener = urllib.request.build_opener(proxy_handler)
    # 创建请求对象
    request = urllib.request.Request(url=url, headers=headers)
    # 使用opener发送请求
    response = opener.open(request, timeout=10)

    # 读取并解码响应内容
    content = response.read().decode('utf-8')

    print(f"响应状态码: {response.getcode()}")
    print("\n响应内容:")
    print(content[:500])  # 打印前500字符，避免内容过长

# 异常处理
except HTTPError as e:
    print(f"HTTP错误：状态码 {e.code}，原因：{e.reason}")
except URLError as e:
    print(f"代理/URL错误：{e.reason}（可能代理已失效或格式错误）")
except Exception as e:
    print(f"其他错误：{str(e)}")