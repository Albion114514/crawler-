import urllib.request
import sys
import json
import time
from pathlib import Path  # 用于文件路径处理


def configure_encoding():
    """配置系统编码为utf-8，避免中文乱码"""
    sys.stdout.reconfigure(encoding='utf-8')


def build_url(start: int, limit: int) -> str:
    """构建分页请求URL"""
    base_url = (
        "https://m.douban.com/rexxar/api/v2/subject/recent_hot/movie"
        "?start={start}&limit={limit}"
        "&category=%E7%83%AD%E9%97%A8&type=%E5%85%A8%E9%83%A8&ck=YG49"
    )
    return base_url.format(start=start, limit=limit)


def get_headers() -> dict:
    """获取请求头信息"""
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/142.0.0.0 Safari/537.36",
        "Referer": "https://m.douban.com/movie/explore",
        "Cookie": "omgid=0_2jAiApbABszGS; yyb_muid=198CFEDABF1A61E23F82ED28BEC86044",
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "zh-CN,zh;q=0.9"
    }


def fetch_page_data(url: str, headers: dict) -> dict:
    """发送请求并获取单页数据"""
    try:
        request = urllib.request.Request(url=url, headers=headers)
        with urllib.request.urlopen(request, timeout=10) as response:
            content = response.read().decode('utf-8')
            return json.loads(content)
    except Exception as e:
        print(f"请求失败：{str(e)}")
        return None


def write_to_txt(data: list, page: int, is_last: bool = False) -> None:
    """将单页数据写入TXT文件（当前文件夹下）"""
    # 定义文件路径（当前目录下的douban_movies.txt）
    file_path = Path.cwd() / "douban_movies.txt"

    # 格式化每页数据（只保留关键信息，避免冗余）
    page_content = []
    page_content.append(f"\n===== 第 {page} 页 {'(最后一页)' if is_last else ''} =====")

    for i, movie in enumerate(data, 1):
        # 提取电影核心信息
        title = movie.get('title', '未知名称')
        rating = movie.get('rating', {}).get('value', '暂无评分')
        info = movie.get('card_subtitle', '无信息')
        page_content.append(f"{i}. 名称：{title} | 评分：{rating} | 信息：{info}")

    # 追加写入文件（使用utf-8编码确保中文正常）
    with open(file_path, 'a', encoding='utf-8') as f:
        f.write('\n'.join(page_content))

    print(f"第 {page} 页数据已写入文件：{file_path}")


def crawl_movies(limit: int = 20, delay: int = 3) -> None:
    """主爬取函数：循环分页爬取并处理最后一页逻辑"""
    start = 0
    page = 1
    total = None  # 总数据量（从API获取）

    while True:
        url = build_url(start, limit)
        headers = get_headers()
        print(f"\n===== 正在爬取第 {page} 页（start={start}） =====")

        # 获取当前页数据
        data = fetch_page_data(url, headers)
        if not data:
            print(f"第 {page} 页爬取失败，终止流程")
            break

        # 提取电影列表和总数据量（首次获取总数据量）
        movies = data.get('items', [])
        if total is None:
            total = data.get('total', 0)
            print(f"检测到总数据量：{total} 条")

        # 处理空数据情况
        if not movies:
            print("未获取到电影数据，爬取结束")
            break

        # 判断是否为最后一页（当前页数据结束后达到总数据量）
        is_last = (start + len(movies)) >= total
        # 写入当前页数据到TXT
        write_to_txt(movies, page, is_last)

        # 打印控制台提示
        if is_last:
            print(f"第 {page} 页为最后一页（已获取 {start + len(movies)}/{total} 条数据）")
            break

        # 准备下一页
        start += limit
        page += 1
        time.sleep(delay)


if __name__ == "__main__":
    configure_encoding()
    crawl_movies(limit=20, delay=3)