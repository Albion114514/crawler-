import urllib.request
import urllib.parse
import sys
import json
import time

# 确保系统默认编码正确
sys.stdout.reconfigure(encoding='utf-8')


def get_translation_result(result_data):
    """从API响应中提取翻译结果"""

    # 方法1: 检查普通的翻译结果
    if 'trans_result' in result_data and result_data['trans_result']:
        return result_data['trans_result'][0]['dst']

    # 方法2: 检查另一种结果格式
    elif 'result' in result_data and result_data['result']:
        return result_data['result']['trans_result'][0]['dst']

    # 方法3: 检查词典结果 (您提供的示例格式)
    elif 'data' in result_data and 'dictResult' in result_data['data']:
        dict_result = result_data['data']['dictResult']

        # 提取common中的翻译
        if 'common' in dict_result and 'text' in dict_result['common']:
            return dict_result['common']['text']

        # 或者从collins中提取翻译
        elif 'collins' in dict_result and 'entry' in dict_result['collins']:
            entries = dict_result['collins']['entry']
            for entry in entries:
                if 'value' in entry and entry['value']:
                    for value in entry['value']:
                        if 'tran' in value:
                            return value['tran']

    # 方法4: 检查其他可能的翻译字段
    elif 'data' in result_data and 'trans_result' in result_data['data']:
        return result_data['data']['trans_result'][0]['dst']

    return None


def main():
    # 手动输入要翻译的文本
    query_text = input("请输入要翻译的英文文本: ").strip()
    if not query_text:
        print("输入不能为空！")
        return

    # 百度翻译API接口URL
    base_url = 'https://fanyi.baidu.com/ait/text/translate'

    # 生成当前毫秒级时间戳
    current_milli = int(time.time() * 1000)

    # 请求数据
    data = {
        "corpusIds": [],
        "detectLang": "",
        "domain": "common",
        "from": "en",
        "isAi": False,
        "isIncognitoAI": False,
        "milliTimestamp": current_milli,
        "needPhonetic": False,
        "query": query_text,  # 使用用户输入的文本
        "reference": "",
        "sseStartTime": current_milli - 500,
        "to": "zh"
    }

    # 关键：补充必要请求头
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "Content-Type": "application/json",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": f"https://fanyi.baidu.com/mtpe-individual/transText?query={urllib.parse.quote(data['query'])}&lang={data['from']}2{data['to']}",
        "Origin": "https://fanyi.baidu.com",
        "Accept": "text/event-stream",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7",
        "Cache-Control": "no-cache",
        "Connection": "keep-alive",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin",
        # 注意：以下token和cookie需要定期更新
        "acs-token": "1763056807778_1763076561453_6bPJI7S85GmzRkKRF15ImhNeIOLTTdGmCatyvLBHW7RC0Pb86edBsbRzthzG+CYQuSvtCJMklSr6/zMw5Tt/ejgVeUojKbHTRgGQ423sgLGhyjbxTFkesaJ7lDm72zVmRW7G+R708Cd7JapliaYRuP9jhG/yX/D9LaYwGesubIYb6c+KrXPpWs0nxinx/VxpYi1EsLg/+r5ySm9A/7J6CSMwTLQw0hEFKLlsaJjR0f307tu9BsDuUUCleHNPekKo+CrA+Yq4VLVhkJhxsQQN+Rlh9hFKfvV9OxwfQ1kkd5kBLh7ZzMATqgF/YhMtleA8sbCseVHKU/ymWBCW9ARnNgrH73GNXL6L+uW/lUj2YQWTxlqUrl//LpF59ei+xKj8o9BSRUBGqFDzCq2vX79U47ouezuf56c6aJVtdf6/JpQLEXRPVxuGuz4ioPdV9KA2Mmm/4Ge0CvzB70nIomkfj0PcLj8IaJ9O0miToCBqAso=",
        "Cookie": "MCITY=-%3A; BAIDU_WISE_UID=wapp_1738461952682_823; __bid_n=18cbaac9ec3612886dda0a; H_WISE_SIDS=110085_633613_640446_640315_641034_641044_641048_641124_641118_641122_641112_641117_641173_641321_641593_641592_641586_641588_641589_641807_641805_641838_641796; H_WISE_SIDS_BFESS=110085_633613_640446_640315_641034_641044_641048_641124_641118_641122_641112_641117_641173_641321_641593_641592_641586_641588_641589_641807_641805_641838_641796; BAIDUID=1E33BED2731F08B168D60DA162E5DD27:FG=1; BDUSS=2ZiNnZMVlZJMksxWTNjdUtBbH4xcm55allVaDQ5dWtuMUxVd3Z6RjRiNEJtY2RvSVFBQUFBJCQAAAAAAQAAAAEAAAAQ-gGEwLzLucLlzNg1MjEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEMoGgBDKBod; BDUSS_BFESS=2ZiNnZMVlZJMksxWTNjdUtBbH4xcm55allVaDQ5dWtuMUxVd3Z6RjRiNEJtY2RvSVFBQUFBJCQAAAAAAQAAAAEAAAAQ-gGEwLzLucLlzNg1MjEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEMoGgBDKBod; BAIDUID_BFESS=1E33BED2731F08B168D60DA162E5DD27:FG=1; ZFY=ONvravhnxJ2i7gX:AGfhwiuyNfl:AXRXBrMEESK5XDHmY:C; PSTM=1762950931; H_PS_PSSID=63142_65312_65361_65522_65621_65758_65759_65789_65780_65920_65969_65986_66058_66115_66147_66212_66218_66181_66241_66170_66297_66337_66330_66353_66285_66257_66397_66392_66393_66432; BIDUPSID=14A0DFA39AACD3A60CFB0EDF17459682; ariaappid=c890648bf4dd00d05eb9751dd0548c30; ariauseGraymode=false; AIT_PERSONAL_VERSION=1; AIT_ENTERPRISE_VERSION=1; RT=\"z=1&dm=baidu.com&si=616e4cd5-8fe7-4634-97a2-d5337c98e144&ss=mhy21c2v&sl=4&tt=5gk&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf\"; ab_sr=1.0.1_NGRiMGUyNzY2NWQ1MzNhNWJjN2QzMzNlNmVlN2EyOWVhM2Q5YzA2OGI3YTJhNTI1MWQ3NTc5ZDA1YTI1YjY0MzU2NDUwNjFkMWJiN2VlOWI1ZTA0ZDZjZTYzZmYwZTgwOGFjYmRhMDRhYjJkYjM2M2FhMGU3OGQ3ZmQ3OWJiZjQ1NDZlNTE4NjRmNGIzODM5MWZhMjQwZTc1ZDJkMTRjOQ=="
    }

    # 数据转为JSON格式
    data_encode = json.dumps(data).encode('utf-8')

    # 创建请求对象
    request = urllib.request.Request(url=base_url, data=data_encode, headers=headers, method='POST')

    print(f"\n正在翻译: {query_text}")
    print("-" * 50)

    try:
        # 发送请求并解析SSE响应
        with urllib.request.urlopen(request) as response:
            print(f"响应状态码: {response.getcode()}")

            # 读取SSE流
            for line in response:
                line = line.decode('utf-8').strip()
                if not line:
                    continue

                # SSE格式通常为 "data: {json数据}"
                if line.startswith('data:'):
                    json_data = line[5:].strip()
                    try:
                        result = json.loads(json_data)
                        print(f"收到数据: {result}")
                        print()

                        # 检查是否有错误
                        if 'errno' in result and result['errno'] != 0:
                            print(f"API错误: {result.get('errmsg', '未知错误')}")
                            break

                        # 提取翻译结果
                        translation = get_translation_result(result)
                        if translation:
                            print("=" * 50)
                            print(f"原文: {query_text}")
                            print(f"翻译: {translation}")
                            print("=" * 50)
                            break
                        else:
                            print("未找到翻译结果，继续等待...")

                    except json.JSONDecodeError as e:
                        print(f"JSON解析错误: {e}, 原始数据: {json_data}")
                        continue

    except urllib.error.HTTPError as e:
        print(f"HTTP错误: {e.code} - {e.reason}")
        error_detail = e.read().decode('utf-8')
        print(f"错误详情: {error_detail}")

        # 如果token或cookie过期
        if e.code == 403:
            print("\n提示: acs-token 或 Cookie 可能已过期，请更新!")
    except Exception as e:
        print(f"请求失败: {str(e)}")


if __name__ == "__main__":
    main()