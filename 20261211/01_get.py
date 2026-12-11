import requests

# 请求 https://jsonplaceholder.typicode.com/posts/1
# 打印 status_code、r.json() 里的 title

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=5)      # 必须带超时，否则网络不通时程序无限等待
print(response.status_code)
print(response.json()["title"])