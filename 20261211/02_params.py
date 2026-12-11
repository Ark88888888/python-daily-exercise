import requests

# 请求 https://httpbin.org/get，用 params 传 {"name": "hugong", "city": "dongguan"}
# 打印 r.url，看参数是怎么拼上去的

params = {
    "name": "hugong",
    "city": "dongguan",
}
url = "https://httpbin.org/get"          # 不要手写 ?，也不要多余路径，requests 会自动拼
response = requests.get(url, params=params, timeout=5)

print("状态码    :", response.status_code)
print("拼接后URL :", response.url)
print("服务端收到:", response.json()["args"])
