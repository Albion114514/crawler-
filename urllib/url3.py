import urllib
import urllib.request

url = 'http://www.baidu.com'
# 下载网页
urllib.request.urlretrieve(url, 'baidu.html')
# 下载图片
urllib.request.urlretrieve(url='https://th.bing.com/th/id/R.00d457eda174eef4dc9e7918c724342d?rik=IlcOEV8Y684%2fVw&riu'
                               '=http%3a%2f%2fi0.hdslb.com%2fbfs%2farchive%2fdb1019dab15629536280ab6527324bd647e5e59f'
                               '.jpg&ehk=Xp0jMo%2fLXwiIgpv4kzvtJeylxOzomfhMpU4jL6al3Qc%3d&risl=&pid=ImgRaw&r=0',
                           filename='OWVERWATCH_0.jpg')
# 下载视频
