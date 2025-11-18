'''
XPath解析相关说明及用法示例
XPath是一种在XML和HTML文档中查找信息的语言，常用于网页数据爬取时定位和提取元素
'''

# 一、XPath使用准备
## 1. 安装必要的库
# 由于Python标准库中没有直接支持XPath解析HTML/XML的模块，通常使用lxml库（高效的XML/HTML解析器）
# 安装命令（使用豆瓣镜像源加速下载，国内网络环境下推荐）：
# pip install lxml -i https://pypi.douban.com/simple

## 2. 导入模块
# 从lxml库中导入etree模块，该模块提供了XPath解析的核心功能
from lxml import etree

## 3. 解析本地HTML/XML文件
# 使用etree.parse()方法可以解析本地存储的HTML或XML文件
# 示例：解析当前目录下的"test.html"文件，返回一个可进行XPath查询的树结构对象
html_tree = etree.parse("test.html")  # 注意：文件路径需正确，若文件有语法错误可能会抛出解析异常

## 4. 解析网络响应的HTML内容
# 在爬虫场景中，常从服务器获取响应（如通过requests库请求网页），需先将响应内容解码为字符串再解析
# 示例：假设response是通过requests.get()获取的响应对象
# response.read()读取响应字节流，.decode('utf-8')将字节流解码为utf-8编码的字符串
# etree.HTML()方法会自动修正HTML中的不规范语法（如缺失闭合标签），返回可查询的树结构
# html_tree = etree.HTML(response.read().decode('utf-8'))


# 二、XPath基本语法及用法
## 1. 路径查询（通过节点层级定位）
# ① //：表示从当前节点开始，查找所有子孙节点（不考虑层级深度，最常用）
# 示例：//div  表示查找文档中所有的div标签节点（无论在哪个层级）
# ② /：表示从当前节点开始，查找直接子节点（必须是紧邻的下一级节点）
# 示例：/html/body/div  表示查找html标签下的直接子节点body，再找body下的直接子节点div（仅一级）


## 2. 谓词查询（通过条件过滤节点，谓词写在[]中）
# 示例：//div[@id]  表示查找所有带有id属性的div节点（不限制id的具体值）
# 拓展：谓词中可使用索引（注意XPath索引从1开始），如//ul/li[1] 表示查找ul下的第1个li子节点


## 3. 属性查询（通过属性值精确定位节点）
# 语法：//标签名[@属性名="属性值"]
# 示例：//div[@id="maincontent"]  表示查找id属性值为"maincontent"的div节点
# 拓展：也可查询其他属性，如//p[@class="intro"] 查找class为"intro"的p节点


## 4. 模糊查询（通过属性值包含/开头等特征定位节点）
# ① contains(@属性名, "特征字符串")：匹配属性值中包含指定字符串的节点
# 示例：//div[contains(@id, "he")]  表示查找id属性值中包含"he"的div节点（如id为"hehe"、"she"等）
# ② starts-with(@属性名, "特征字符串")：匹配属性值以指定字符串开头的节点
# 示例：//div[starts-with(@id, "he")]  表示查找id属性值以"he"开头的div节点（如id为"hello"、"hey"等）
# 拓展：ends-with(@属性名, "特征字符串")可匹配以指定字符串结尾的节点（部分解析器需开启特定配置支持）


# 三、XPath查询执行
# 通过树结构对象的.xpath()方法执行XPath表达式，返回查询结果（通常是列表，包含匹配的节点或文本等）
# 示例：获取所有id包含"he"的div节点的文本内容
# result = html_tree.xpath('//div[contains(@id, "he")]/text()')  # /text()表示提取节点的文本内容
# print(result)  # 输出：列表形式的匹配文本
