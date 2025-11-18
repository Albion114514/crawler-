import json
import urllib.request
import sys
import time
from pathlib import Path
from bs4 import BeautifulSoup  # 用于解析HTML内容

# 3. HTTPError特点：该异常针对浏览器无法连接到服务器的场景设计，
#    会返回具体的HTTP状态码（如404、500等），并提示错误原因，帮助定位问题页面
# 4. 实际应用：使用urllib发送网络请求时，可能因网络问题、服务器故障等导致请求失败，
#    此时可通过try-except结构捕获URLError和HTTPError这两类异常，
#    从而增强代码的健壮性，避免程序因未处理的异常而崩溃

# 以下为相关异常处理示例（结合上述说明）


sys.stdout.reconfigure(encoding='utf-8')

base_url = "https://book.douban.com/latest?subcat=%E5%85%A8%E9%83%A8"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "Referer": "https://book.douban.com/",
    "Cookie": "_ga_PRH9EWN86K=GS1.2.1731127408.1.0.1731127408.0.0.0; _vwo_uuid_v2=D1B6CC4ACAB1B70CE4E5B12048F8C69BD|f2eeea256fdbfeeb60f843c9389b7733; _ga_RXNMP372GL=GS1.1.1734322200.4.1.1734322371.60.0.0; ll=\"118318\"; bid=I7_rn9bXkSU; _ga=GA1.2.1729192737.1725329721; _ga_Y4GN1R87RG=GS1.1.1743743609.1.0.1743743612.0.0.0; viewed=\"37361785_37401446_37165968_36875657_37041278_35393810_3146218_34887617_27193718_34934543\"; __utma=30149280.749614915.1703675236.1755050938.1759491185.97; __utmz=30149280.1759491185.97.94.utmcsr=cn.bing.com|utmccn=(referral)|utmcmd=referral|utmcct=/; dbcl2=\"292281969:UYEQHrhCRzs\"; push_noty_num=0; push_doumail_num=0; ck=YG49; ap_v=0,6.0; frodotk_db=\"8b11a47d136b3373a134ed773a419a59\"; _pk_ref.100001.3ac3=%5B%22%22%2C%22%22%2C1763256547%2C%22https%3A%2F%2Fwww.douban.com%2F%22%5D; _pk_id.100001.3ac3=2e4444ed7c369743.1763256547.; _pk_ses.100001.3ac3=1; __yadk_uid=on9N7NHSHwRRObYcJHw3zJuavbZFBGW6",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-User": "?1"
}

request = urllib.request.Request(url=base_url, headers=headers)
response = urllib.request.urlopen(request)
content = response.read().decode('utf-8')
# data = json.loads(content)
# print(data)
print(content)
