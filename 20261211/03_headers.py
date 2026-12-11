import requests

# 请求 https://api.github.com/zen
# 自定义 User-Agent 为 "MyFirstScript/1.0"
# 打印返回的那句话（GitHub 会随机返回一条禅语）

url = "https://api.github.com/zen"
headers = {"User-Agent": "MyFirstScript/1.0"}
response = requests.get(url, headers=headers, timeout=5)

print("状态码:", response.status_code)
print("禅语  :", response.text)          # text 已按响应头编码解码好，不必 content.decode()