from lxml import etree

# xpath解析——本地文件etree.parse与服务器相应的数据etree.HTML()

# 使用 HTMLParser 来解析 HTML 文件
parser = etree.HTMLParser()
tree = etree.parse('解析1.html', parser)

print(tree)
# 此时结果如下，原因在于html中有不成对的元素，直接添加'/'解决


'''C:\apps\pytorch\python.exe C:\nice_try\PY1016\爬虫学习\解析\解析1.py 
Traceback (most recent call last):
  File "C:\nice_try\PY1016\爬虫学习\解析\解析1.py", line 5, in <module>
    tree=etree.parse('解析1.html')
         ^^^^^^^^^^^^^^^^^^^^^^^
  File "src/lxml/etree.pyx", line 3541, in lxml.etree.parse
  File "src/lxml/parser.pxi", line 1879, in lxml.etree._parseDocument
  File "src/lxml/parser.pxi", line 1905, in lxml.etree._parseDocumentFromURL
  File "src/lxml/parser.pxi", line 1808, in lxml.etree._parseDocFromFile
  File "src/lxml/parser.pxi", line 1180, in lxml.etree._BaseParser._parseDocFromFile
  File "src/lxml/parser.pxi", line 618, in lxml.etree._ParserContext._handleParseResultDoc
  File "src/lxml/parser.pxi", line 718, in lxml.etree._handleParseResult
  File "src/lxml/parser.pxi", line 657, in lxml.etree._raiseParseError
  File "解析1.html", line 7
lxml.etree.XMLSyntaxError: Opening and ending tag mismatch: meta line 6 and head, line 7, column 8
'''

# 提取 HTML 中所有表格里所有行的表头单元格（th）
table1 = tree.xpath('//table/tr/th')

print(table1)
print()
print(len(table1))
print()
'''        <table border="1" id="data-table">
            <tr>
                <th>ID</th>
                <th>名称</th>
                <th>状态</th>
'''
# [<Element th at 0x1e503e5c380>, <Element th at 0x1e503e5c4c0>, <Element th at 0x1e503e5c3c0>]
#
# 3

# @表示条件,'@A="a"'，谓词查询；'@B,"b"',模糊查询；'text（）'，内容查询,可用and逻辑连接
# [contains(@id,"1"]/text()，条件为id包含1
# [starts-with(@id,"1"]/text(),条件为id以1开头
# [starts-with(@id,"1"]/@class,text()，id为1开头的class
table2 = tree.xpath('//ul[@id="user-list"]//text()')
print(table2)
print(len(table2))
print()
'''
        <ul id="user-list">
            <li class="user-item">
                <span class="name">张三</span>
                <span class="age">25</span>
            </li>
            <li class="user-item">
                <span class="name">李四</span>
                <span class="age">30</span>
            </li>
        </ul>
    
'''
# [<Element div at 0x2517d420800>, <Element div at 0x2517d4208c0>]
#
# 2


# 如果你想清理文本内容（去除空白字符）
cleaned_texts = [text.strip() for text in table2 if text.strip()]
print("清理后的文本:", cleaned_texts)
print("清理后的数量:", len(cleaned_texts))
print()

# 查询包含数字的td
tables3 = tree.xpath('//td[contains(text(), "0") or contains(text(), "1") or contains(text(), "2")]')
print(tables3)