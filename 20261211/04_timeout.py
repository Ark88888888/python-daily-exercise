import requests

# 请求 https://httpbin.org/delay/5，timeout=1
# 用 try/except 捕获 requests.exceptions.Timeout，打印"超时了"

url = "https://httpbin.org/delay/5"
try:
    response = requests.get(url, timeout=1)
    print(response.text)
except requests.exceptions.Timeout:
    print("超时了")
except requests.exceptions.RequestException as e:
    print("请求失败:", e)
