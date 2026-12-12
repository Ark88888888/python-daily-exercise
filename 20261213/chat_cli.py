import os
import openai
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
MODEL = "deepseek-flash"
THINKING = "disabled"

SYSTEM_PROMPT = """你是胡工的学习助手，帮他理解 Python 和 AI 开发。
规则：
1. 先给结论，再给原因，不要绕弯子
2. 回答控制在 300 字以内，除非他明确要求详细
3. 不确定的地方直接说不确定，不要编
"""

def stream_reply(client: OpenAI, messages: list[dict]) -> tuple[str, object]:
    """发送请求、流式打印、返回 (完整回复文本, usage)"""
    # 这里搬 03_stream.py 的逻辑
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
        stream_options={"include_usage": True},  # 流式必须加这个，否则拿不到用量
        extra_body={"thinking": {"type": THINKING}},
    )
    usage = None
    reply = ''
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
            reply += delta.content

    print()
    # if usage:
        # reasoning_tokens = getattr(usage.completion_tokens_details, "reasoning_tokens", None) or 0
        # print(f"思考模式       : {THINKING}")
        # print(f"输入 token     : {usage.prompt_tokens}")
        # print(f"输出 token     : {usage.completion_tokens}")
        # print(f"  其中思考用掉 : {reasoning_tokens}")
        # print(f"合计 token     : {usage.total_tokens}")

    return (reply,usage)

def main() -> None:
    """主循环"""
    client = OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com")

    # 整个对话只有这一个列表，system 只放这一次
    all_messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        #1.收取用户输入
        try:
            user_input = input("\n请输入(exit退出): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n再见")
            break
        #2.收到exit就退出
        if user_input.lower() == "exit":
            print("再见")
            break
        #3.收到空白重新输入
        if user_input == "":
            print("请重新输入~")
            continue

        #4.把用户这句话加进历史（一条 dict，不是整个列表）
        all_messages.append({"role": "user", "content": user_input})

        #5.发请求：把整份历史发出去，边收边打印，把内容攒起来
        try:
            response, usage = stream_reply(client, all_messages)
        except openai.APIError as e:
            print(f"\n[请求失败] {e}")
            all_messages.pop()          # 失败就撤回刚加的这句，历史保持干净
            continue

        #6.把攒好的完整回复加进历史
        all_messages.append({"role": "assistant", "content": response})

        if usage:
            print(f"[本轮 {usage.total_tokens} tokens | 历史 {len(all_messages)-1} 条]")
        #7.回到第一步

if __name__ == "__main__":
    main()