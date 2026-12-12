# -*- coding: utf-8 -*-
"""命令行聊天机器人：多轮上下文 + 流式输出 + 命令控制

与 chat_cli.py 的差别：
  1. 命令词集中成常量，加命令只改一处
  2. 客户端创建单独成函数，缺密钥时给人话而不是堆栈
  3. 历史长度有上限，超出自动成对丢弃最早的对话
  4. stream_reply 只负责"取数据 + 打到屏幕"，统计信息由调用方决定是否打印
"""
import os
import sys

import openai
from dotenv import load_dotenv
from openai import OpenAI

MODEL = "deepseek-flash"
THINKING = "disabled"

SYSTEM_PROMPT = (
    "你是胡工的学习助手，帮他理解 Python 与 AI 应用开发。\n"
    "规则：\n"
    "1. 先给结论，再讲原因，不绕弯子\n"
    "2. 默认控制在 300 字内，他明确要求详细时才展开\n"
    "3. 不确定就直说，不要编造\n"
)

EXIT_WORDS = {"exit", "quit", "q"}
CLEAR_WORDS = {"clear", "reset"}
MAX_TURNS = 12          # 最多保留最近 12 轮；改成 0 表示不限制


def build_client() -> OpenAI:
    """创建客户端。密钥缺失时给出可读提示，而不是甩一堆异常堆栈。"""
    load_dotenv()
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        sys.exit(
            "未找到 DEEPSEEK_API_KEY。\n"
            "请在项目根目录的 .env 文件里写一行：\n"
            "    DEEPSEEK_API_KEY=sk-你的密钥"
        )
    return OpenAI(api_key=api_key, base_url="https://api.deepseek.com")


def stream_reply(client: OpenAI, messages: list[dict]) -> tuple[str, object]:
    """发一次请求，边流式打印边累积，返回 (完整回复文本, usage)。

    本函数只管"把内容取出来并显示"，不打印任何统计信息，
    展示方式留给调用方决定（命令行 / 写日志 / 静默）。
    """
    stream = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        stream=True,
        stream_options={"include_usage": True},   # 不开这个，流式拿不到用量
        extra_body={"thinking": {"type": THINKING}},
    )

    reply = ""
    usage = None

    for chunk in stream:
        # 末块只带用量、choices 为空，必须先拦下，否则下一行会 IndexError
        if chunk.usage:
            usage = chunk.usage
            continue
        if not chunk.choices:
            continue

        delta = chunk.choices[0].delta

        # 思考模式关闭时这个属性根本不存在，只能 getattr，不能直接访问
        reasoning = getattr(delta, "reasoning_content", None)
        if reasoning:
            print(f"\033[90m{reasoning}\033[0m", end="", flush=True)

        if delta.content:
            reply += delta.content
            print(delta.content, end="", flush=True)

    print()          # 收尾换行，否则下一轮输入提示会贴在答案末尾
    return reply, usage


def trim_history(messages: list[dict], max_turns: int) -> int:
    """历史超过 max_turns 轮时，从最早处成对删除，返回丢弃的轮数。

    两条约定：
      - messages[0] 恒为 system，只从下标 1 开始删，system 永远保留；
      - 每轮固定两条（user + assistant），成对删，避免出现以 assistant 开头的孤立历史。
    """
    if max_turns <= 0:
        return 0

    dropped = 0
    while len(messages) > 1 + max_turns * 2:
        del messages[1:3]
        dropped += 1
    return dropped


def main() -> None:
    client = build_client()
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("命令：exit 退出  |  clear 清空历史  |  直接回车跳过")

    while True:
        try:
            user_input = input("\n你：").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n再见")
            return

        lowered = user_input.lower()

        if lowered in EXIT_WORDS:
            print("再见")
            return

        if lowered in CLEAR_WORDS:
            messages.clear()
            messages.append({"role": "system", "content": SYSTEM_PROMPT})
            print("[历史已清空]")
            continue

        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})
        print("AI：", end="")

        try:
            reply, usage = stream_reply(client, messages)
        except openai.APIError as exc:
            print(f"\n[请求失败] {exc}")
            messages.pop()        # 撤回刚加的这句，别在历史里留下没人回答的问题
            continue

        messages.append({"role": "assistant", "content": reply})

        dropped = trim_history(messages, MAX_TURNS)
        note = f" | 丢弃 {dropped} 轮最早对话" if dropped else ""
        if usage:
            print(f"[{usage.total_tokens} tokens | 历史 {len(messages) - 1} 条{note}]")


if __name__ == "__main__":
    main()