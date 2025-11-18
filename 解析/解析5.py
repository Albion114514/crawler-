# ====================== BeautifulSoup 基本简介 ======================
# 1. BeautifulSoup 简称：bs4
# 2. 什么是 BeautifulSoup？
#    BeautifulSoup 是一个 HTML/XML 解析库，核心功能是解析 HTML/XML 文档并提取数据，常与 requests 等网络请求库配合，用于网页爬虫的数据解析环节。
# 3. 优缺点：
#    - 缺点：解析效率不如 lxml 库高
#    - 优点：接口设计人性化，使用门槛低，对新手友好，API 直观易上手

# ====================== BeautifulSoup 安装及创建 ======================
# 1. 安装
#    使用 pip 命令安装：pip install bs4
# 2. 导入
from bs4 import BeautifulSoup  # 从 bs4 库中导入 BeautifulSoup 类
# 3. 创建解析对象
#    - 场景1：解析服务器响应的 HTML 内容（需结合 requests 库）
# import requests
# response = requests.get("https://example.com")  # 发送 HTTP 请求获取页面响应
# soup = BeautifulSoup(response.content.decode('utf-8'), 'lxml')  # 解析响应内容，指定解析器为 lxml（需提前安装 lxml 库：pip install lxml）
#    - 场景2：解析本地 HTML 文件
# soup = BeautifulSoup(open('local_html_file.html', encoding='utf-8'), 'lxml')  # 解析本地文件，指定编码为 utf-8（默认编码是 gbk，需按需指定）
# 注意：若不指定解析器，BeautifulSoup 会自动选择内置解析器，但推荐显式指定 lxml 以保证解析稳定性

# ====================== BeautifulSoup 节点定位 ======================
# 1. 根据标签名直接查找节点
# soup.a  # 只会返回文档中第一个 <a> 标签对象
# soup.a.name  # 获取该 <a> 标签的标签名（如 'a'）
# soup.a.attrs  # 获取该 <a> 标签的所有属性，返回字典格式（如 {'href': 'xxx', 'class': ['xxx']}）

# 2. find() 函数（返回第一个匹配的标签对象）
#    - 示例1：find('a')  # 查找并返回第一个 <a> 标签
#    - 示例2：find('a', title='示例标题')  # 查找 title 属性为“示例标题”的第一个 <a> 标签
#    - 示例3：find('div', class_='content')  # 查找 class 属性为“content”的第一个 <div> 标签（class 后加下划线避免与 Python 关键字冲突）
#    - 示例4：find('p', attrs={'id': 'info'})  # 通过 attrs 参数传入字典，查找 id 为“info”的第一个 <p> 标签


# ====================== BeautifulSoup 综合解析案例 ======================
# 基于urllib文件夹中的url8_1.py和url11_1.py改编
# 功能：使用BeautifulSoup解析豆瓣图书和电影信息

import urllib.request
import urllib.parse
import sys
import time
import json
import re
from bs4 import BeautifulSoup
from urllib.error import URLError, HTTPError
from pathlib import Path


# ====================== 基础配置 ======================
def configure_encoding():
    """配置系统编码为utf-8，确保中文正常显示"""
    sys.stdout.reconfigure(encoding='utf-8')


def get_headers():
    """获取请求头信息"""
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/142.0.0.0 Safari/537.36",
        "Referer": "https://book.douban.com/",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,"
                  "application/signed-exchange;v=b3;q=0.7",
        "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
        "Upgrade-Insecure-Requests": "1"
    }


# ====================== BeautifulSoup 解析函数 ======================
def parse_douban_books(html_content):
    """
    解析豆瓣图书页面信息
    演示BeautifulSoup的多种解析方法
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    books_data = []

    try:
        # 方法1：使用find()查找单个元素
        # 查找图书列表容器
        books_container = soup.find('div', class_='article')
        if not books_container:
            print("未找到图书列表容器")
            return books_data

        # 方法2：使用find_all()查找所有匹配元素
        # 查找所有图书条目
        book_items = books_container.find_all('li', class_='subject-item')

        for item in book_items:
            book_info = {}

            # 方法3：使用select()进行CSS选择器查找
            # 查找图书标题链接
            title_link = item.select_one('.info h2 a')
            if title_link:
                book_info['书名'] = title_link.get_text(strip=True)
                book_info['链接'] = title_link.get('href', '')

            # 方法4：查找属性值
            # 查找评分信息
            rating_span = item.find('span', class_='rating_nums')
            if rating_span:
                book_info['评分'] = rating_span.get_text(strip=True)

            # 方法5：查找嵌套元素
            # 查找作者和出版信息
            pub_info = item.find('div', class_='pub')
            if pub_info:
                book_info['出版信息'] = pub_info.get_text(strip=True)

            # 方法6：查找特定class的元素
            # 查找简介信息
            abstract_p = item.find('p')
            if abstract_p:
                book_info['简介'] = abstract_p.get_text(strip=True)

            books_data.append(book_info)

    except Exception as e:
        print(f"解析图书信息时出错：{e}")

    return books_data


def parse_douban_movies(html_content):
    """
    解析豆瓣电影页面信息
    演示BeautifulSoup的高级解析技巧
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    movies_data = []

    try:
        # 方法1：根据ID查找元素
        nowplaying_container = soup.find('div', id='nowplaying')
        if not nowplaying_container:
            print("未找到正在上映电影容器")
            return movies_data

        # 方法2：使用正则表达式查找class
        movie_items = nowplaying_container.find_all('li', class_=re.compile(r'list-item'))

        for item in movie_items:
            movie_info = {}

            # 方法3：从data属性中提取信息（豆瓣常用方式）
            movie_info['电影名称'] = item.get('data-title', '未知')
            movie_info['评分'] = item.get('data-score', '暂无评分')
            movie_info['导演'] = item.get('data-director', '未知')
            movie_info['主演'] = item.get('data-actors', '未知')
            movie_info['类型'] = item.get('data-category', '未知')
            movie_info['地区'] = item.get('data-region', '未知')

            # 方法4：查找子元素
            # 查找海报图片
            poster_img = item.find('img')
            if poster_img:
                movie_info['海报链接'] = poster_img.get('src', '')

            # 方法5：查找特定结构的元素
            # 查找购票链接
            ticket_link = item.find('a', class_='ticket-btn')
            if ticket_link:
                movie_info['购票链接'] = ticket_link.get('href', '')

            movies_data.append(movie_info)

    except Exception as e:
        print(f"解析电影信息时出错：{e}")

    return movies_data


def extract_chinese_content(html_content):
    """
    提取页面中的中文内容
    演示BeautifulSoup的文本处理能力
    """
    soup = BeautifulSoup(html_content, 'html.parser')

    # 方法1：获取页面所有文本
    raw_text = soup.get_text()

    # 方法2：过滤中文内容
    chinese_pattern = re.compile(r'[\u4e00-\u9fa5，。；：？！""''《》【】、,.:;?!()（）0-9a-zA-Z]+')
    chinese_items = chinese_pattern.findall(raw_text)
    chinese_text = ''.join(chinese_items)

    # 方法3：清理和格式化文本
    cleaned_text = re.sub(r'\s+', ' ', chinese_text).strip()

    return cleaned_text


# ====================== 网络请求函数 ======================
def fetch_page_content(url, headers):
    """发送请求并获取页面内容"""
    try:
        request = urllib.request.Request(url=url, headers=headers)
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.read().decode('utf-8')
    except HTTPError as e:
        print(f"HTTP错误：状态码 {e.code}，URL：{url}")
        return None
    except URLError as e:
        print(f"网络错误：{e.reason}，URL：{url}")
        return None
    except Exception as e:
        print(f"请求异常：{str(e)}")
        return None


# ====================== 数据保存函数 ======================
def save_to_json(data, filename):
    """将数据保存为JSON文件"""
    try:
        # 确保解析5文件夹存在
        output_dir = Path.cwd() / "解析5"
        output_dir.mkdir(exist_ok=True)
        
        file_path = output_dir / filename
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"数据已保存到：{file_path}")
    except Exception as e:
        print(f"保存文件失败：{e}")


def save_to_txt(data, filename):
    """将数据保存为TXT文件"""
    try:
        # 确保解析5文件夹存在
        output_dir = Path.cwd() / "解析5"
        output_dir.mkdir(exist_ok=True)
        
        file_path = output_dir / filename
        with open(file_path, 'w', encoding='utf-8') as f:
            if isinstance(data, list):
                for item in data:
                    f.write(str(item) + '\n' + '=' * 50 + '\n')
            else:
                f.write(str(data))
        print(f"数据已保存到：{file_path}")
    except Exception as e:
        print(f"保存文件失败：{e}")


# ====================== BeautifulSoup 方法演示 ======================
def demonstrate_beautifulsoup_methods(html_content):
    """
    演示BeautifulSoup的各种方法和技巧
    """
    soup = BeautifulSoup(html_content, 'html.parser')

    print("\n" + "=" * 60)
    print("BeautifulSoup 方法演示")
    print("=" * 60)

    # 1. 基本导航方法
    print("\n1. 基本导航方法：")
    print(f"   页面标题：{soup.title.get_text() if soup.title else '无标题'}")
    print(f"   页面标题标签名：{soup.title.name if soup.title else '无标题'}")

    # 2. 查找方法演示
    print("\n2. 查找方法演示：")

    # find() 方法
    first_link = soup.find('a')
    print(f"   第一个链接：{first_link.get_text(strip=True) if first_link else '无链接'}")

    # find_all() 方法
    all_links = soup.find_all('a')[:5]  # 只取前5个
    print(f"   前5个链接数量：{len(all_links)}")

    # select() 方法（CSS选择器）
    selected_elements = soup.select('div, span, p')[:5]  # 只取前5个
    print(f"   CSS选择器找到的元素数量：{len(selected_elements)}")

    # 3. 属性操作演示
    print("\n3. 属性操作演示：")
    if first_link:
        print(f"   第一个链接的href属性：{first_link.get('href', '无')}")
        print(f"   第一个链接的所有属性：{first_link.attrs}")

    # 4. 文本内容提取
    print("\n4. 文本内容提取：")
    paragraphs = soup.find_all('p')[:3]  # 只取前3个段落
    for i, p in enumerate(paragraphs, 1):
        text = p.get_text(strip=True)
        if text:
            print(f"   段落{i}：{text[:50]}...")  # 只显示前50个字符

    # 5. 父子兄弟节点导航
    print("\n5. 节点关系导航：")
    if first_link and first_link.parent:
        print(f"   第一个链接的父标签：{first_link.parent.name}")
    if first_link and first_link.next_sibling:
        print(f"   第一个链接的下一个兄弟节点类型：{type(first_link.next_sibling).__name__}")


# ====================== 主函数 ======================
def main():
    """主函数：演示BeautifulSoup解析功能"""
    configure_encoding()

    # URL配置
    urls = {
        'books': 'https://book.douban.com/latest?subcat=%E5%85%A8%E9%83%A8',
        'movies': 'https://movie.douban.com/cinema/nowplaying/chengdu/'
    }

    headers = get_headers()

    print("BeautifulSoup 综合解析案例")
    print("=" * 60)

    # 1. 解析豆瓣图书
    print("\n正在解析豆瓣图书页面...")
    books_html = fetch_page_content(urls['books'], headers)
    if books_html:
        books_data = parse_douban_books(books_html)
        if books_data:
            print(f"成功解析 {len(books_data)} 本图书信息")
            save_to_json(books_data, 'douban_books_beautifulsoup.json')
            save_to_txt(books_data, 'douban_books_beautifulsoup.txt')

        # 演示BeautifulSoup方法
        demonstrate_beautifulsoup_methods(books_html)

    # 2. 解析豆瓣电影
    print("\n正在解析豆瓣电影页面...")
    movies_html = fetch_page_content(urls['movies'], headers)
    if movies_html:
        movies_data = parse_douban_movies(movies_html)
        if movies_data:
            print(f"成功解析 {len(movies_data)} 部电影信息")
            save_to_json(movies_data, 'douban_movies_beautifulsoup.json')
            save_to_txt(movies_data, 'douban_movies_beautifulsoup.txt')

        # 提取中文内容
        chinese_content = extract_chinese_content(movies_html)
        save_to_txt(chinese_content, 'douban_movies_chinese_content.txt')

    # 3. 显示解析结果摘要
    print("\n" + "=" * 60)
    print("解析结果摘要")
    print("=" * 60)

    if books_html and books_data:
        print(f"\n图书解析结果：")
        for i, book in enumerate(books_data[:3], 1):  # 显示前3本
            print(f"  {i}. {book.get('书名', '未知')} - 评分：{book.get('评分', '无')}")

    if movies_html and movies_data:
        print(f"\n电影解析结果：")
        for i, movie in enumerate(movies_data[:3], 1):  # 显示前3部
            print(f"  {i}. {movie.get('电影名称', '未知')} - 评分：{movie.get('评分', '无')}")

    print("\nBeautifulSoup解析案例完成！")
    print("生成的文件：")
    print("  - douban_books_beautifulsoup.json")
    print("  - douban_books_beautifulsoup.txt")
    print("  - douban_movies_beautifulsoup.json")
    print("  - douban_movies_beautifulsoup.txt")
    print("  - douban_movies_chinese_content.txt")


# ====================== 程序入口 ======================
if __name__ == "__main__":
    main()
