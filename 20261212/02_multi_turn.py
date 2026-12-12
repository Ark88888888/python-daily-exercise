import os
from dotenv import load_dotenv
from openai import OpenAI

# 第一轮：问"世界上最高的山是哪座"
# 第二轮：问"第二高的呢"
# 每轮结束打印完整 messages，观察它是怎么变长的

load_dotenv()

client = OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com")

# Round 1
messages = [{"role": "user", "content": "世界上最高的山是哪座?"}]
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    extra_body={"thinking": {"type": "disabled"}}      #关闭"思考模式"
)

messages.append(response.choices[0].message)
print(f"Messages Round 1: {messages}")

# Round 2
messages.append({"role": "user", "content": "第二高的呢?"})
response = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    extra_body={"thinking": {"type": "disabled"}}      #关闭"思考模式"
)

messages.append(response.choices[0].message)
print(f"Messages Round 2: {messages}")