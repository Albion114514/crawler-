import urllib.request
import sys
import time
from urllib.error import URLError, HTTPError


# 配置编码，确保中文正常显示
sys.stdout.reconfigure(encoding='utf-8')

# 1. 从表格提取代理，构建代理池（格式："http://IP:端口"，因所有代理类型为HTTP）
PROXY_POOL = [
    "http://121.43.43.217:10007",    # 杭州市
    "http://103.85.53.62:8080",      # 广州市
    "http://101.132.134.160:8888",   # 上海市
    "http://121.43.150.231:3128",    # 杭州市
    "http://103.85.53.62:8080",      # 广州市（重复项，保留原始数据）
    "http://103.118.44.31:8080",     # 柬埔寨
    "http://118.178.197.213:3128",   # 杭州市
    "http://8.212.165.33:3333",      # 菲律宾 马尼拉
    "http://49.65.124.192:3128",     # 南京市
    "http://221.231.13.198:1080",    # 盐城市
    "http://8.140.235.207:9001",     # 北京市
    "http://103.158.62.186:8088"     # 孟加拉
]

# 目标URL（查询IP，用于验证代理是否生效）
TARGET_URL = "https://cn.bing.com/search?q=%E6%9C%AC%E5%9C%B0ip%E6%9F%A5%E8%AF%A2&PC=U316&FORM=CHROMN"

# 请求头
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/142.0.0.0 Safari/537.36"
}


def validate_proxy(proxy: str) -> bool:
    """验证单个代理是否有效（能成功建立连接并返回200状态码）"""
    try:
        # 创建代理处理器（同时支持http和https请求）
        proxy_handler = urllib.request.ProxyHandler({
            "http": proxy,
            "https": proxy
        })
        opener = urllib.request.build_opener(proxy_handler)
        # 发送验证请求（超时5秒，避免无响应代理阻塞）
        request = urllib.request.Request(TARGET_URL, headers=headers)
        with opener.open(request, timeout=5) as response:
            return response.getcode() == 200  # 状态码200视为有效
    except:
        return False  # 任何异常均视为无效


def get_valid_proxies() -> list:
    """筛选代理池中的有效代理，返回可用代理列表"""
    print("===== 开始验证代理池有效性 =====")
    valid_proxies = []
    for idx, proxy in enumerate(PROXY_POOL, 1):
        # 简化显示（IP:端口）
        proxy_simple = proxy.replace("http://", "")
        if validate_proxy(proxy):
            valid_proxies.append(proxy)
            print(f"[{idx}/{len(PROXY_POOL)}] 有效代理：{proxy_simple}")
        else:
            print(f"[{idx}/{len(PROXY_POOL)}] 无效代理：{proxy_simple}")
        time.sleep(0.5)  # 降低验证频率，避免被目标服务器限制
    print(f"===== 代理验证完成，有效代理共 {len(valid_proxies)} 个 =====")
    return valid_proxies


def request_with_proxy_pool(valid_proxies: list):
    """使用有效代理池发送请求，自动切换代理直到成功"""
    if not valid_proxies:
        print("❌ 无有效代理，无法发送请求")
        return

    print("\n===== 开始使用代理池发送请求 =====")
    for i, proxy in enumerate(valid_proxies, 1):
        proxy_simple = proxy.replace("http://", "")
        try:
            print(f"\n[{i}/{len(valid_proxies)}] 尝试使用代理：{proxy_simple}")
            # 创建代理处理器
            proxy_handler = urllib.request.ProxyHandler({
                "http": proxy,
                "https": proxy
            })
            opener = urllib.request.build_opener(proxy_handler)
            # 发送请求（超时10秒）
            request = urllib.request.Request(TARGET_URL, headers=headers)
            with opener.open(request, timeout=10) as response:
                content = response.read().decode('utf-8')
                print(f"✅ 请求成功！状态码：{response.getcode()}")
                print("响应内容预览（前500字符）：")
                print(content[:500])
                return  # 成功后退出
        except HTTPError as e:
            print(f"❌ HTTP错误（状态码：{e.code}），切换下一个代理")
        except URLError as e:
            print(f"❌ 代理连接失败（原因：{e.reason}），切换下一个代理")
        except Exception as e:
            print(f"❌ 未知错误（{str(e)}），切换下一个代理")
    print("\n❌ 所有代理均尝试失败，请求未完成")


if __name__ == "__main__":
    # 1. 获取有效代理
    valid_proxies = get_valid_proxies()
    # 2. 使用有效代理发送请求
    request_with_proxy_pool(valid_proxies)