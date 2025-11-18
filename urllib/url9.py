import urllib.request
import urllib.parse
import sys
import json
import time

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

# 初始页码起始位置
start = 0
# 每次加载数量（固定20）
limit = 20

while True:
    # 动态构造带当前start参数的URL
    url = (f'https://m.douban.com/rexxar/api/v2/subject/recent_hot/movie?start={start}&limit={limit}'
           f'&category=%E7%83%AD%E9%97%A8&type=%E5%85%A8%E9%83%A8&ck=YG49')

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/142.0.0.0"
                      "Safari/537.36",
        "Referer": "https://m.douban.com/movie/explore",
        "Cookie": "omgid=0_2jAiApbABszGS; yyb_muid=198CFEDABF1A61E23F82ED28BEC86044",
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "zh-CN,zh;q=0.9"
    }

    request = urllib.request.Request(url=url, headers=headers)
    response=urllib.request.urlopen(request)
    content=response.read().decode('utf-8')
    data=json.loads(content)
    print(data)
    print()

    start += limit
    time.sleep(3)

