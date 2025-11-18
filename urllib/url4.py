import urllib.request
import urllib.parse
import sys

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

# 使用urllib.parse.quote函数正确处理中文URL参数
search_query = '尚硅谷'
encoded_query = urllib.parse.quote(search_query)
url = 'https://www.baidu.com/s?wd=' + encoded_query

# response = urllib.request.urlopen(url)
# url的组成

# 协议        主机                端口号    路径   参数      锚点
# http/https  www.baidu.com      80/443    s    wd=尚硅谷   #
# http                           80
# https                          443
# mysql                          3306
# oracle                         1521
# redis                          6379
# mongodb                        27017


# content = response.read().decode('utf-8')
# print(content)  # 改成https后报错

'''
user-agent
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36
'''
# User Agent（用户代理，简称UA）
# - 定义：是一个特殊字符串头。
# - 功能：使服务器能够识别客户端的操作系统及版本、CPU类型、浏览器及版本、浏览器内核、渲染引擎、浏览器语言、浏览器插件等信息。
# - 应用价值：服务器可依据UA实现内容适配（如区分移动端和PC端页面）、用户行为分析（如统计不同浏览器的使用率）等操作，是网络交互中实现“差异化响应”的重要依据之一。

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/142.0.0.0 "
                  "Safari/537.36"
}

# 创建请求对象（确保使用正确的参数格式）
'''Request参数——def __init__(self,
             url: str,
             data: Buffer | Buffer | SupportsRead[bytes] | Iterable[bytes] | None = None,
             headers: MutableMapping[str, str] = {},
             origin_req_host: str | None = None,
             unverifiable: bool = False,
             method: str | None = None) -> N'''
req = urllib.request.Request(
    url=url,
    headers=headers
)

try:
    # 使用创建的请求对象发送请求
    with urllib.request.urlopen(req) as response:
        # 读取响应内容并解码
        content = response.read().decode('utf-8')
        print(content)
except urllib.error.URLError as e:
    print(f'URL错误: {e}')
except UnicodeError as e:
    print(f'编码错误: {e}')
except Exception as e:
    print(f'发生错误: {e}')
