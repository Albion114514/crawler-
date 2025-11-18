import urllib.request
import urllib.parse
import sys
import json
import time

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

url = 'https://movie.douban.com/cinema/nowplaying/chengdu/'

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/142.0.0.0 "
                  "Safari/537.36"
}

request=urllib.request.Request(url=url,headers=headers)

response=urllib.request.urlopen(request)
content=response.read().decode('utf-8')
print(content)

fp=open("movies showing.txt",'w',encoding='utf-8')
fp.write(content)