# Selenium

# 1.什么是Selenium?
# (1) Selenium是一个用于Web应用程序测试的工具。
# (2) Selenium测试直接运行在浏览器中，就像真正的用户在操作一样。
# (3) 支持通过各种driver（FirefoxDriver, InternetExplorerDriver, OperaDriver, ChromeDriver）驱动真实浏览器完成测试。
# (4) selenium也支持无界面浏览器操作的。

# 2.为什么使用selenium?
# 模拟浏览器功能，自动执行网页中的js代码，实现动态加载

# 3.如何安装selenium?
# (1) 操作谷歌浏览器驱动下载地址
#     http://chromedriver.storage.googleapis.com/index.html
# (2) 谷歌浏览器和谷歌浏览器版本之间的映射表
#     http://blog.csdn.net/huilan_same/article/details/51896672
# (3) 查看谷歌浏览器版本
#     谷歌浏览器右上角-->帮助-->关于
# (4) pip install selenium

# 4.selenium的使用步骤?
# (1) 导入: from selenium import webdriver
# (2) 创建谷歌浏览器操作对象:
#     path = 谷歌浏览器驱动文件路径
#     browser = webdriver.Chrome(path)