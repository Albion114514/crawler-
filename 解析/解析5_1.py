# 导入BeautifulSoup类
from bs4 import BeautifulSoup

# ====================== 1. 创建BeautifulSoup解析对象 ======================
# 解析本地HTML文件（指定编码为utf-8，避免中文乱码）
with open('解析5_1.html', 'r', encoding='utf-8') as f:
    # 传入文件内容和解析器（lxml需提前安装：pip install lxml）
    soup = BeautifulSoup(f.read(), 'lxml')


# ====================== 2. 标签名直接定位（获取第一个匹配标签） ======================
print("===== 标签名直接定位 =====")
# 获取第一个h2标签（页面中第一个标题）
first_h2 = soup.h2
print(f"第一个h2标签内容: {first_h2.text}")  # 获取标签内文本
print(f"第一个h2标签名: {first_h2.name}")    # 获取标签名


# ====================== 3. find()方法（获取第一个匹配标签） ======================
print("\n===== find()方法 =====")
# 3.1 按标签名查找：查找第一个book-title类的a标签
first_book_a = soup.find('a', class_='book-title')
print(f"第一本图书标题: {first_book_a['title']}")  # 通过[]获取属性值
print(f"第一本图书链接: {first_book_a.get('href')}")  # 通过get()方法获取属性值（更安全，无属性时返回None）

# 3.2 按id查找：查找id为"movies"的div标签
movie_section = soup.find('div', id='movies')
print(f"电影区块标题: {movie_section.h2.text}")  # 嵌套查找：在movie_section下找h2标签


# ====================== 4. find_all()方法（获取所有匹配标签，返回列表） ======================
print("\n===== find_all()方法 =====")
# 4.1 获取所有图书项（class为book-item的li标签）
all_books = soup.find_all('li', class_='book-item')
print(f"图书总数: {len(all_books)}")

# 遍历图书项，提取详细信息
for book in all_books:
    # 在当前book标签内查找子标签（嵌套查找）
    title = book.find('a', class_='book-title')['title']
    author = book.find('p', class_='book-author').text.split(':', 1)[1].strip()  # 提取作者名
    rating = book.find('span', class_='rating').text.split(':', 1)[1]
    print(f"图书: {title} | 作者: {author} | 评分: {rating}")

# 4.2 获取所有评分标签（不管是图书还是电影的评分）
all_ratings = soup.find_all('span', class_='rating')
print("\n所有评分信息:")
for rating in all_ratings:
    print(rating.text)


# ====================== 5. 获取标签属性与文本 ======================
print("\n===== 属性与文本提取 =====")
# 获取第一个电影项的所有属性（如data-id等自定义属性）
first_movie = soup.find('div', class_='movie-item')
# 注意：class属性返回列表（因为HTML中class可多值），其他属性返回字符串
print(f"电影项所有属性: {first_movie.attrs}")  # 返回属性字典

# 获取霸王别姬的导演信息（通过title属性定位）
bawang = soup.find('a', title='霸王别姬').parent  # 先找电影a标签，再获取父标签（div.movie-item）
director = bawang.find('p', class_='movie-director').text
print(f"霸王别姬导演: {director}")


# ====================== 6. 按层级关系查找（子节点、父节点、兄弟节点） ======================
print("\n===== 层级关系查找 =====")
# 6.1 查找图书列表的直接子节点（所有li标签）
book_list = soup.find('ul', class_='book-list')
book_children = book_list.find_all('li', recursive=False)  # recursive=False：只找直接子节点
print(f"图书列表直接子节点数量: {len(book_children)}")

# 6.2 查找"活着"的下一个兄弟节点（下一本书）
huozhe = soup.find('a', title='活着').parent  # 获取"活着"所在的li标签
next_book = huozhe.next_sibling.next_sibling  # 跳过换行符，获取下一个li
print(f"活着的下一本书: {next_book.find('a')['title']}")