import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

#访问接口进行身份验证, 创建客户端对象
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)
#发送请求
response = client.chat.completions.create(
    model="deepseek-flash",     #选择的模型
    messages=[
        {"role": "user", "content": "用一句话解释什么是HTTP"},
    ],
    extra_body={"thinking": {"type": "disabled"}},      #关闭"思考模式"
)

print(response.choices[0].message.content)
print("用量:", response.usage)
