import urllib.request
import urllib.parse
import sys

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

# 'https://www.baidu.com/s?wd=尚硅谷&sex=男'
base_url = 'http://www.baidu.com/s?'

data = {
    'wd': '尚硅谷',
    'sex': '男'
}
# print(urllib.parse.urlencode(data))
# wd=%E5%B0%9A%E7%A1%85%E8%B0%B7&sex=%E7%94%B7，自动生成'&'

data_encode = urllib.parse.urlencode(data)
url = base_url + data_encode

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/142.0.0.0 "
                  "Safari/537.36"
}

request = urllib.request.Request(url=url, headers=headers)
response = urllib.request.urlopen(request)
print(response.read().decode('utf-8'))

'''<div class="cos-row summary-bottom_2tl1f  " style="justify-content:space-between;align-items:flex-end;" 
data-sanssr-cmpt="card/www-summary"><!--s-data:{"summaryData":{"generalLines":[{"prefixTime":"2023年8月1日",
"data":[{"text":"<em>尚硅谷</em>是笔试+面试通过后，交200块钱定金，等到开班直接补齐学费，没有试听环节。"}],"clamp":2}],"isSingleLine":false},"isPc":true,
"summarySpan":12,"rightGrid":0,"hasBottom":[{"src":"https://t7.baidu.com/it/u=3932976914,
892058382&fm=3031&app=3031&size=re3,
2&q=75&n=0&g=3n&f=JPEG&fmt=auto&maxorilen2heic=2000000?s=61866CB21E5459EB01D9EDE203007033","isCut":false,"width":800,
"height":493,"type":"y","grid":"3","ratio":1.5,"border":"sc-image-rounded-tr-xs sc-image-rounded-br-xs","urlParams":{
"type":"pc","tcUrl":"http://www.baidu'''
