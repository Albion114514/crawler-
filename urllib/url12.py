import urllib.request
import urllib.parse
import sys
import json
import time
import gzip  # 用于处理gzip压缩
from io import BytesIO
from urllib.error import URLError, HTTPError  # 导入异常类

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

# 3. HTTPError特点：该异常针对浏览器无法连接到服务器的场景设计，
#    会返回具体的HTTP状态码（如404、500等），并提示错误原因，帮助定位问题页面
# 4. 实际应用：使用urllib发送网络请求时，可能因网络问题、服务器故障等导致请求失败，
#    此时可通过try-except结构捕获URLError和HTTPError这两类异常，
#    从而增强代码的健壮性，避免程序因未处理的异常而崩溃

url = 'https://weibo.com/ajax/profile/info?uid=5259369874'

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 "
                  "Safari/537.36",
    "accept": "application/json, text/plain, */*",
    "accept-encoding": "gzip, deflate, br, zstd",  # 支持gzip等压缩
    "accept-language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
    "client-version": "v2.47.136",
    # cookie包含个人登录信息，使用其能进入网站的各种页面
    "cookie": "SINAGLOBAL=7939307579970.84.1741352727484; "
              "SCF=AkQX-bphvJgd_kQ_zWYgVuhNvaghFo6ha5dKGaQakI3Y4YSZJV9FINCYgaculxfqhJ3RhGYWyDfYgGE4UNLb3GQ.; "
              "SUBP=0033WrSXqPxfM725Ws9jqgMF55529P9D9WFw8TCVAWZrbp2WHDf0EkO05JpX5KMhUgL"
              ".FoM4SKnNeo5NSo22dJLoIp7LxKML1KBLBKnLxKqL1hnLBoMN1K-RS0z7S0qp; UOR=,,cn.bing.com; "
              "ULV=1762221965376:16:1:1:7887674556815.912.1762221965374:1761786999499; ALF=1765540875; "
              "SUB=_2A25EEAdbDeRhGeFH7loW8i7LzT2IHXVnbAaTrDV8PUJbkNANLUHckW1NevAY-Yge1qwWPg9HzMSQpCPDlGvhctsD; "
              "XSRF-TOKEN=1H7tB-x29c3_s1NBwrktr5I0; PC_TOKEN=d8e3e7fd53; "
              "WBPSESS"
              "=X_RvWNdo8ZNpu8gzZGRSs9sri6uwhUNovKr2BLcmoy10DOyZaJaCRY8Y4lIdTBEdWDZ8dqpdzHBJ_O50UcC9bDoojOukllXAn45AXKbpJ7e6ZjL1G931PaZhZ-qpzDIvDwrY8-eZsZu3V5SitW5BLg==",
    "priority": "u=1, i",
    # referer用于判断当前路径是不是由上一个路径进来的，一般情况下用作图片防盗链
    "referer": "https://weibo.com/u/5259369874",
    "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "server-version": "v2025.11.13.2",
    "x-requested-with": "XMLHttpRequest",
    "x-xsrf-token": "1H7tB-x29c3_s1NBwrktr5I0"
}

try:
    # 创建请求对象
    request = urllib.request.Request(url=url, headers=headers)
    # 发送请求
    with urllib.request.urlopen(request) as response:
        # 读取原始二进制响应（未解码）
        raw_data = response.read()

        # 出现 UnicodeDecodeError: 'utf-8' codec can't decode byte 0x8b in position 1 错误的原因是：
        # 响应内容使用了 gzip 压缩（响应头 content-encoding: gzip 已说明），直接用 utf-8 解码二进制数据会失败。

        # 检查响应是否被gzip压缩
        content_encoding = response.getheader('Content-Encoding')
        if content_encoding == 'gzip':
            # 解压gzip数据
            with gzip.GzipFile(fileobj=BytesIO(raw_data)) as f:
                content = f.read().decode('utf-8')  # 解压后再用utf-8解码
        else:
            # 非gzip压缩直接解码
            content = raw_data.decode('utf-8')

        # 解析JSON数据
        data = json.loads(content)

        # 输出结果
        print(f"响应状态码: {response.getcode()}")
        print("\n解析后的JSON数据:")
        print(json.dumps(data, indent=2, ensure_ascii=False))  # 格式化输出，中文正常显示

# 异常处理（结合之前学习的URLError/HTTPError知识）
except HTTPError as e:
    print(f"HTTP错误：状态码 {e.code}，原因：{e.reason}")
except URLError as e:
    print(f"URL错误：请求失败，原因：{e.reason}")
except Exception as e:
    print(f"其他错误：{str(e)}")
