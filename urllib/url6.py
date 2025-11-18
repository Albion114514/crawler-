import urllib.request
import urllib.parse
import sys
import json

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

# 修正：使用正确的百度翻译API接口URL
base_url = 'https://fanyi.baidu.com/sug'

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/142.0.0.0 "
                  "Safari/537.36",
    # 修正：添加必要的请求头
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://fanyi.baidu.com/"
}

# post请求的参数必须编码，须要显示地写进Request的参数里
data = {
    'kw': 'crawler'
}
data_encode = urllib.parse.urlencode(data).encode('utf-8')  # 转为字节

# 修正：创建Request对象
request = urllib.request.Request(url=base_url, data=data_encode, headers=headers)

# 修正：添加错误处理
try:
    response = urllib.request.urlopen(request)
    # 修正：正确读取和显示响应内容
    result = response.read().decode('utf-8')
    print(f"响应状态码: {response.getcode()}")
    print(f"响应内容: {json.loads(result)}")
    print(f"响应内容类型: {type(result)}")
except urllib.error.URLError as e:
    print(f"请求失败: {e.reason}")
except Exception as e:
    print(f"发生错误: {e}")

# 响应状态码: 200
# 响应内容: {'errno': 0, 'data': [{'k': 'crawler', 'v': 'n. 爬行者，爬行动物'}, {'k': 'crawlers', 'v': 'n. 爬行者，爬行动物(
    # crawler的名词复数 ); 童裤'}, {'k': 'crawler crane', 'v': '履带吊，履带起重机，履带式起重机'}, {'k': 'crawler tractor', 'v': '履带式拖拉机'}],
    # 'logid': 1090888911}

# 响应内容类型: <class 'str'>
