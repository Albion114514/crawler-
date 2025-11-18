import re
import urllib.request
import sys
from bs4 import BeautifulSoup
from urllib.error import URLError, HTTPError


def configure_encoding():
    """配置系统编码为utf-8，确保中文正常显示"""
    sys.stdout.reconfigure(encoding='utf-8')


def get_headers():
    """获取请求头信息"""
    return {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "Referer": "https://book.douban.com/",
        "Cookie": "_ga_PRH9EWN86K=GS1.2.1731127408.1.0.1731127408.0.0.0; _vwo_uuid_v2=D1B6CC4ACAB1B70CE4E5B12048F8C69BD|f2eeea256fdbfeeb60f843c9389b7733; _ga_RXNMP372GL=GS1.1.1734322200.4.1.1734322371.60.0.0; ll=\"118318\"; bid=I7_rn9bXkSU; _ga=GA1.2.1729192737.1725329721; _ga_Y4GN1R87RG=GS1.1.1743743609.1.0.1743743612.0.0.0; viewed=\"37361785_37401446_37165968_36875657_37041278_35393810_3146218_34887617_27193718_34934543\"; __utma=30149280.749614915.1703675236.1755050938.1759491185.97; __utmz=30149280.1759491185.97.94.utmcsr=cn.bing.com|utmccn=(referral)|utmcmd=referral|utmcct=/; dbcl2=\"292281969:UYEQHrhCRzs\"; push_noty_num=0; push_doumail_num=0; ck=YG49; ap_v=0,6.0; frodotk_db=\"8b11a47d136b3373a134ed773a419a59\"; _pk_ref.100001.3ac3=%5B%22%22%2C%22%22%2C1763256547%2C%22https%3A%2F%2Fwww.douban.com%2F%22%5D; _pk_id.100001.3ac3=2e4444ed7c369743.1763256547.; _pk_ses.100001.3ac3=1; __yadk_uid=on9N7NHSHwRRObYcJHw3zJuavbZFBGW6",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
        "Upgrade-Insecure-Requests": "1"
    }


def fetch_page_content(url, headers):
    """发送请求并获取页面内容（去除HTML标签）"""
    try:
        request = urllib.request.Request(url=url, headers=headers)
        with urllib.request.urlopen(request, timeout=10) as response:
            # 读取页面内容并解析HTML
            html_content = response.read().decode('utf-8')
            soup = BeautifulSoup(html_content, 'html.parser')
            # 去除所有HTML标签，保留文本内容
            raw_text = soup.get_text(strip=False)
            return raw_text
    except HTTPError as e:
        print(f"HTTP错误：状态码 {e.code}，URL：{url}")
        return None
    except URLError as e:
        print(f"网络错误：{e.reason}，URL：{url}")
        return None
    except Exception as e:
        print(f"请求异常：{str(e)}")
        return None


def filter_chinese(text):
    """过滤出中文及常用标点（保留核心可读内容）"""
    if not text:
        return ""
    # 正则匹配：中文（\u4e00-\u9fa5）、中文标点（，。；：？！“”‘’《》【】）、数字和英文（可选保留）
    # 如需仅保留纯中文，可删除 [0-9a-zA-Z]
    chinese_pattern = re.compile(r'[\u4e00-\u9fa5，。；：？！“”‘’《》【】、,.:;?!()（）0-9a-zA-Z]+')
    chinese_items = chinese_pattern.findall(text)
    # 合并匹配结果
    return ''.join(chinese_items)


def format_content(text, line_length=50):
    """格式化内容：按固定长度换行，去除多余空格"""
    if not text:
        return "无有效内容"
    # 去除连续空格和换行
    cleaned = re.sub(r'\s+', ' ', text).strip()
    # 按指定长度拆分换行
    formatted = []
    for i in range(0, len(cleaned), line_length):
        formatted.append(cleaned[i:i + line_length])
    return '\n'.join(formatted)


def main():
    """主函数：串联流程执行"""
    configure_encoding()
    base_url = "https://book.douban.com/latest?subcat=%E5%85%A8%E9%83%A8"

    # 1. 获取页面原始文本
    print("正在请求页面内容...")
    raw_text = fetch_page_content(base_url, get_headers())
    if not raw_text:
        print("无法获取页面内容，程序终止")
        return

    # 2. 过滤中文内容
    print("\n正在过滤中文内容...")
    chinese_text = filter_chinese(raw_text)

    # 3. 格式化并输出
    print("\n===== 过滤后的中文内容（已格式化） =====")
    print(format_content(chinese_text))


if __name__ == "__main__":
    main()