import urllib
import urllib.request

url = 'http://www.baidu.com'

response = urllib.request.urlopen(url)

# print(type(response))  # <class 'http.client.HTTPResponse'>

# content = response.read(100)  # 按字节读
# rint(content)  # <class 'http.client.HTTPResponse'>b'<!DOCTYPE '(html>\n<html>\n<head>\n)

# print()
# content = response.readline() # 一行
content = response.readlines()
# print(content)

print(response.getcode())  # 返回状态码200表示没问题，404等就是异常
print(response.geturl())  # 返回response对应的地址
print(response.getheaders())  # 返回网站的状态信息
