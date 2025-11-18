import urllib.request
import sys
import json
import time
from pathlib import Path

try:
    from jsonpath_ng import jsonpath, parse
except ImportError:
    print("请安装jsonpath-ng库：pip install jsonpath-ng")
    sys.exit(1)


# ("$.items[*].title", "提取所有电影标题"),
# ("$.items[0].title", "提取第一部电影标题"),
# ("$.items[-1].title", "提取最后一部电影标题"),
# ("$.items[0:2].title", "提取前3部电影标题"),
# ("$.items[?(@.rating.value > 8.0)]", "提取评分大于8.0的电影"),
# ("$.items[*].rating.value", "提取所有评分"),
# ("$.total", "提取总数量"),
# ("$..title", "递归查找所有title字段"),
# ("$.items[*].[title, rating.value]", "提取每部电影的标题和评分")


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


def extract_with_jsonpath(data: dict, jsonpath_expr: str):
    """使用JSONPath提取数据"""
    try:
        jsonpath_expression = parse(jsonpath_expr)
        matches = jsonpath_expression.find(data)
        return [match.value for match in matches]
    except Exception as e:
        print(f"JSONPath解析错误：{str(e)}")
        return []


def write_to_txt(data: list, page: int, is_last: bool = False) -> None:
    """将单页数据写入TXT文件（当前文件夹下）"""
    # 定义文件路径（当前目录下的douban_movies_jsonpath.txt）
    file_path = Path.cwd() / "解析4/douban_movies_jsonpath.txt"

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


def write_json_to_file(data: dict, filename: str = "douban_api_response.json") -> None:
    """将原始JSON数据写入文件，便于分析JSONPath"""
    file_path = Path.cwd() / filename
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"原始JSON数据已保存到：{file_path}")
    except Exception as e:
        print(f"保存JSON文件失败：{str(e)}")


def demonstrate_jsonpath_usage(data: dict) -> None:
    """演示JSONPath的各种用法"""
    print("\n" + "=" * 60)
    print("JSONPath 解析演示")
    print("=" * 60)

    # 1. 提取所有电影标题
    titles = extract_with_jsonpath(data, '$.items[*].title')
    print(f"\n1. 所有电影标题（共{len(titles)}部）：")
    for i, title in enumerate(titles[:5], 1):  # 只显示前5部
        print(f"   {i}. {title}")
    if len(titles) > 5:
        print(f"   ... 还有{len(titles) - 5}部")

    # 2. 提取所有评分
    ratings = extract_with_jsonpath(data, '$.items[*].rating.value')
    print(f"\n2. 所有评分：")
    print(f"   {ratings}")

    # 3. 提取评分大于8.0的电影
    high_rated_movies = extract_with_jsonpath(data, '$.items[?(@.rating.value > 8.0)].title')
    print(f"\n3. 评分大于8.0的电影（共{len(high_rated_movies)}部）：")
    for i, title in enumerate(high_rated_movies, 1):
        print(f"   {i}. {title}")

    # 4. 提取前3部电影的完整信息
    top3_movies = extract_with_jsonpath(data, '$.items[0:2]')
    print(f"\n4. 前3部电影的详细信息：")
    for i, movie in enumerate(top3_movies, 1):
        title = movie.get('title', '未知')
        rating = movie.get('rating', {}).get('value', '暂无')
        print(f"   {i}. {title} - 评分:{rating}")

    # 5. 提取总数据量
    total_count = extract_with_jsonpath(data, '$.total')
    print(f"\n5. 总数据量：{total_count[0] if total_count else '未知'}")

    # 6. 提取所有电影的类型信息
    types = extract_with_jsonpath(data, '$.items[*].card_subtitle')
    print(f"\n6. 电影类型信息示例：")
    for i, movie_type in enumerate(types[:3], 1):
        print(f"   {i}. {movie_type}")


def crawl_movies_with_jsonpath(limit: int = 20, delay: int = 3) -> None:
    """使用JSONPath的主爬取函数"""
    start = 0
    page = 1
    total = None

    # 清空之前的结果文件
    output_file = Path.cwd() / "douban_movies_jsonpath.txt"
    if output_file.exists():
        output_file.unlink()

    while True:
        url = build_url(start, limit)
        headers = get_headers()
        print(f"\n===== 正在爬取第 {page} 页（start={start}） =====")

        # 获取当前页数据
        data = fetch_page_data(url, headers)
        if not data:
            print(f"第 {page} 页爬取失败，终止流程")
            break

        # 保存原始JSON数据（仅第一页，用于演示）
        if page == 1:
            write_json_to_file(data, "douban_first_page.json")
            demonstrate_jsonpath_usage(data)

        # 使用JSONPath提取电影列表
        movies = extract_with_jsonpath(data, '$.items[*]')

        # 使用JSONPath提取总数据量
        if total is None:
            total_matches = extract_with_jsonpath(data, '$.total')
            total = total_matches[0] if total_matches else 0
            print(f"检测到总数据量：{total} 条")

        # 处理空数据情况
        if not movies:
            print("未获取到电影数据，爬取结束")
            break

        # 判断是否为最后一页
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


def jsonpath_examples():
    """JSONPath语法示例和说明"""
    print("\n" + "=" * 60)
    print("JSONPath 语法示例说明")
    print("=" * 60)
    examples = [
        ("$.items[*].title", "提取所有电影标题"),
        ("$.items[0].title", "提取第一部电影标题"),
        ("$.items[-1].title", "提取最后一部电影标题"),
        ("$.items[0:2].title", "提取前3部电影标题"),
        ("$.items[?(@.rating.value > 8.0)]", "提取评分大于8.0的电影"),
        ("$.items[*].rating.value", "提取所有评分"),
        ("$.total", "提取总数量"),
        ("$..title", "递归查找所有title字段"),
        ("$.items[*].[title, rating.value]", "提取每部电影的标题和评分")
    ]

    for expr, desc in examples:
        print(f"\n表达式: {expr}")
        print(f"说明: {desc}")


if __name__ == "__main__":
    configure_encoding()

    print("豆瓣电影API数据爬取 - JSONPath解析版本")
    print("=" * 60)

    # 显示JSONPath语法示例
    jsonpath_examples()

    # 开始爬取
    crawl_movies_with_jsonpath(limit=10, delay=2)

    print("\n" + "=" * 60)
    print("爬取完成！")
    print("生成文件：")
    print("1. douban_movies_jsonpath.txt - 格式化的电影数据")
    print("2. douban_first_page.json - 第一页原始JSON数据（用于JSONPath分析）")
    print("=" * 60)
