import re

# 从浏览器 F12 → Network 复制的原始请求报文
# 注意 1：三引号里直接按回车写真实换行，不要敲 \r\n 这几个字符
# 注意 2：原报文里的 Cookie 行已删除——Cookie 等于登录凭证，绝不能进仓库
raw_request = """GET / HTTP/1.1
Host: www.baidu.com
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8
Accept-Encoding: gzip, deflate, br, zstd
Accept-Language: zh-CN,zh;q=0.9
Connection: keep-alive
Sec-Fetch-Dest: document
Sec-Fetch-Mode: navigate
Sec-Fetch-Site: none
Sec-Fetch-User: ?1
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36
sec-ch-ua: "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"
sec-ch-ua-mobile: ?0
sec-ch-ua-platform: "Windows"
"""

# 响应报文（F12 → Response Headers 里能看到这一整段）
raw_response = """HTTP/1.1 200 OK
Cache-Control: private
Content-Type: text/html; charset=utf-8
Server: BWS/1.1
"""


def get_method(raw: str) -> str:
    """返回 GET / POST / PUT / DELETE"""
    m = re.match(r'^([A-Z]+)\s+\S+\s+HTTP/\d\.\d', raw.strip())
    return m.group(1) if m else ""


def get_status(raw: str) -> int:
    """从响应报文里返回状态码，如 200"""
    m = re.match(r'^HTTP/\d\.\d\s+(\d{3})', raw.strip())
    return int(m.group(1)) if m else 0


def get_headers(raw: str) -> dict:
    """返回 {'Host': '...', 'User-Agent': '...'}"""
    return dict(re.findall(r'^([\w-]+):\s*(.+)$', raw, re.MULTILINE))


if __name__ == '__main__':
    print("方法   :", get_method(raw_request))
    print("状态码 :", get_status(raw_response))

    headers = get_headers(raw_request)
    print("头数量 :", len(headers))
    print("Host   :", headers.get("Host"))
    print("UA     :", headers.get("User-Agent"))