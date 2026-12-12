import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

THINKING = "disabled"        # 改这里切换："enabled" 开启思考，"disabled" 关闭

messages = [{"role": "user", "content": "详细介绍HTTP协议的五个特点，不少于300字"}]

stream = client.chat.completions.create(
    model="deepseek-flash",
    messages=messages,
    stream=True,
    stream_options={"include_usage": True},      # 流式必须加这个，否则拿不到用量
    extra_body={"thinking": {"type": THINKING}},
)

usage = None
for chunk in stream:
    # ① 最后一个块只有 usage，choices 是空列表，必须先判断，否则下一行会 IndexError
    if chunk.usage:
        usage = chunk.usage
        continue
    if not chunk.choices:
        continue

    delta = chunk.choices[0].delta

    # ② 思考内容：只有开启思考时才有这个字段。关闭时属性不存在，必须用 getattr 兜底，
    #    直接写 if delta.reasoning_content 会抛 AttributeError
    reasoning = getattr(delta, "reasoning_content", None)
    if reasoning:
        print(f"\033[90m{reasoning}\033[0m", end="", flush=True)

    # ③ 正式回答
    if delta.content:
        print(delta.content, end="", flush=True)

print("\n")
if usage:
    reasoning_tokens = getattr(usage.completion_tokens_details, "reasoning_tokens", None) or 0
    print(f"思考模式       : {THINKING}")
    print(f"输入 token     : {usage.prompt_tokens}")
    print(f"输出 token     : {usage.completion_tokens}")
    print(f"  其中思考用掉 : {reasoning_tokens}")
    print(f"合计 token     : {usage.total_tokens}")