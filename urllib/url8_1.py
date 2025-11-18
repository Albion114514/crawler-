import urllib.request
import urllib.parse
import sys
import time
from bs4 import BeautifulSoup  # 导入HTML解析库

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')

url = 'https://movie.douban.com/cinema/nowplaying/chengdu/'

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/114.0.0.0 Safari/537.36",  # 调整为较新的UA
    "Referer": "https://movie.douban.com/"  # 增加Referer头，降低反爬概率
}


def get_movie_data():
    try:
        # 发送请求获取页面内容
        request = urllib.request.Request(url=url, headers=headers)
        response = urllib.request.urlopen(request)
        content = response.read().decode('utf-8')

        # 解析HTML
        soup = BeautifulSoup(content, 'html.parser')

        # 提取正在上映的电影
        nowplaying_movies = extract_nowplaying(soup)
        # 提取即将上映的电影
        coming_movies = extract_coming_soon(soup)

        return nowplaying_movies, coming_movies

    except Exception as e:
        print(f"获取数据失败：{e}")
        return [], []


def extract_nowplaying(soup):
    """提取正在上映的电影数据"""
    nowplaying_list = []
    # 定位正在上映电影的容器（根据豆瓣页面结构）
    nowplaying_container = soup.find('div', id='nowplaying')
    if not nowplaying_container:
        return nowplaying_list

    # 遍历每个电影条目
    for item in nowplaying_container.find_all('li', class_='list-item'):
        # 从data属性中提取核心信息（豆瓣页面将关键信息存在data-*属性中）
        movie_info = {
            '电影名称': item.get('data-title', '未知'),
            '评分': item.get('data-score', '暂无评分'),
            '导演': item.get('data-director', '未知'),
            '主演': item.get('data-actors', '未知'),
            '上映地区': item.get('data-region', '未知'),
            '类型': item.get('data-category', '未知')
        }
        nowplaying_list.append(movie_info)

    return nowplaying_list


def extract_coming_soon(soup):
    """提取即将上映的电影数据"""
    coming_list = []
    # 定位即将上映电影的容器
    coming_container = soup.find('div', class_='coming-soon')
    if not coming_container:
        return coming_list

    # 遍历每个即将上映的电影条目
    for item in coming_container.find_all('li'):
        # 提取电影名称
        title_tag = item.find('h3', class_='title')
        title = title_tag.get_text(strip=True) if title_tag else '未知'

        # 提取上映日期
        date_tag = item.find('div', class_='release-date')
        release_date = date_tag.get_text(strip=True) if date_tag else '未知'

        # 提取主演信息
        star_tag = item.find('div', class_='star')
        stars = star_tag.get_text(strip=True).replace('主演：', '') if star_tag else '未知'

        # 提取想看人数
        wish_tag = item.find('div', class_='wish')
        wish_count = wish_tag.get_text(strip=True).replace('人想看', '') if wish_tag else '0'

        coming_info = {
            '电影名称': title,
            '上映日期': release_date,
            '主演': stars,
            '想看人数': wish_count
        }
        coming_list.append(coming_info)

    return coming_list


if __name__ == "__main__":
    print("正在获取豆瓣电影数据...\n")
    time.sleep(1)  # 轻微延迟，降低反爬风险

    nowplaying, coming = get_movie_data()

    # 打印正在上映的电影
    print("=" * 50)
    print("正在上映的电影：")
    print("=" * 50)
    for i, movie in enumerate(nowplaying[:10], 1):  # 只显示前10部
        print(f"{i}. 电影名称：{movie['电影名称']}")
        print(f"   评分：{movie['评分']} | 导演：{movie['导演']}")
        print(f"   主演：{movie['主演']} | 类型：{movie['类型']}\n")

    # 打印即将上映的电影
    # print("=" * 50)
    # print("即将上映的电影：")
    # print("=" * 50)
    for i, movie in enumerate(coming[:10], 1):  # 只显示前10部
        print(f"{i}. 电影名称：{movie['电影名称']}")
        print(f"   上映日期：{movie['上映日期']} | 主演：{movie['主演']}")
        print(f"   想看人数：{movie['想看人数']}\n")