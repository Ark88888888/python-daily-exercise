# 20261213 · CLI 聊天机器人

第 3 周（HTTP + requests + 大模型 API）的收尾项目。一个能在命令行连续对话的机器人，支持多轮上下文、流式输出和历史管理。

## 文件说明

| 文件 | 说明 |
|---|---|
| `chat_cli.py` | 第一版。能多轮对话、流式输出、异常兜底，不支持 `clear` |
| `chat_cli_doubao.py` | 重构版。命令集中管理、历史自动裁剪、密钥缺失时友好提示 |

两个都能跑，重构版多三个能力。想看差别直接对读 `main()`。

## 环境准备

**1. Python**

本项目使用仓库根目录的虚拟环境 `G:\Python-Project\python-daily-exercise\.venv`（Python 3.14）。

**2. 安装依赖**

```powershell
G:\Python-Project\python-daily-exercise\.venv\Scripts\pip.exe install openai python-dotenv
```

**3. 配置密钥**

在仓库根目录（不是本文件夹）建 `.env`：

```
DEEPSEEK_API_KEY=sk-你的密钥
```

密钥在 https://platform.deepseek.com/api_keys 创建，只在创建时显示一次，记得当场保存。

`.env` 已列入 `.gitignore`，不会被提交。

## 运行

```powershell
cd G:\Python-Project\python-daily-exercise\20261213
G:\Python-Project\python-daily-exercise\.venv\Scripts\python.exe chat_cli_doubao.py
```

> 用 PyCharm 的 **Terminal** 标签页跑，不要用 Run 窗口——Run 窗口对 `input()` + 流式的混用支持不稳定，可能出现输入卡住或提示错位。

## 命令

| 命令 | 作用 |
|---|---|
| `exit` / `quit` / `q` | 退出（`chat_cli.py` 只认 `exit`） |
| `clear` / `reset` | 清空历史，system 提示保留（仅重构版支持） |
| 直接回车 | 跳过，不发送请求 |
| `Ctrl+C` | 优雅退出 |

## 两个版本的区别

| 能力 | `chat_cli.py` | `chat_cli_doubao.py` |
|---|---|---|
| 多轮上下文 | ✅ | ✅ |
| 流式输出 | ✅ | ✅ |
| 异常兜底 | ✅ 失败撤回提问 | ✅ 同左 |
| 清空历史 | ❌ | ✅ `clear` |
| 历史长度上限 | ❌ 无限增长 | ✅ 超 12 轮自动丢最早的 |
| 密钥缺失提示 | ❌ 抛堆栈 | ✅ 人话提示 |
| 命令词定义 | 散落在 if 里 | 集中成 `EXIT_WORDS` / `CLEAR_WORDS` |
| Ctrl+C | ❌ 甩堆栈 | ✅ 打印"再见"后退出 |

## 技术要点

### 1. 多轮上下文靠手动拼接

DeepSeek 的对话 API 是**无状态**的，服务端不记任何上下文。想让模型记得上一轮，必须每次把**完整历史**重新发一遍。

整个对话只维护一个列表，system 只在初始化时放一次：

```python
messages = [{"role": "system", "content": SYSTEM_PROMPT}]   # 建一次
...
messages.append({"role": "user", "content": user_input})    # 加一条
reply, usage = stream_reply(client, messages)               # 整份发出去
messages.append({"role": "assistant", "content": reply})    # 加一条
```

三个 role 的职责：

| role | 作用 |
|---|---|
| `system` | 全局指令：定身份、语气、规则。不写则模型用默认人格 |
| `user` | 用户说的话 |
| `assistant` | 模型之前说过的话，拼回去才“记得” |

### 2. 流式输出要一边打印一边累加

屏幕上是一块一块打出来的，但历史里要存的是一整段。所以同一个循环里做两件事：

```python
for chunk in stream:
    ...
    if delta.content:
        reply += delta.content                     # 存进变量
        print(delta.content, end="", flush=True)   # 打到屏幕
```

只写 `print` 不写 `+=`，屏幕看着正常，但历史里是空的，第二轮就失忆。

### 3. 流式拿 usage 必须显式开启

`stream=True` 时默认**不返回**用量。要加：

```python
stream_options={"include_usage": True}
```

开了之后，最后一个块的 `choices` 是空列表、只有 `usage`。所以循环里的判断顺序必须是：

```python
if chunk.usage:        # 先看用量
    usage = chunk.usage
    continue
if not chunk.choices:  # 再看 choices 是否为空
    continue
delta = chunk.choices[0].delta   # 最后才取
```

顺序写反会 `IndexError`。

### 4. 思考模式的字段是“可能不存在”，不是“可能为空”

关闭思考时，服务端不返回 `reasoning_content`，SDK 构造的对象里**没有这个属性**。直接访问抛 `AttributeError`，不是返回 `None`。

```python
reasoning = getattr(delta, "reasoning_content", None)   # 唯一安全写法
```

同一个坑在 `usage.completion_tokens_details.reasoning_tokens` 上也存在。

### 5. 历史不能无限增长

每轮都要全量重发历史，历史越长，单次请求越贵、越慢。重构版用滑动窗口控制：

```python
if len(messages) > 1 + MAX_TURNS * 2:
    del messages[1:3]        # 删最早一问一答
```

两条铁律：

- **从下标 1 开始删**，`messages[0]` 永远是 system，删掉它模型人格就没了
- **成对删（2 条）**，只删一条会出现以 `assistant` 开头的孤立历史，部分接口直接 400

## 踩过的坑

| 现象 | 原因 | 解法 |
|---|---|---|
| `422 thinking.type: unknown variant 'disable'` | 拼写错误，合法值只有 `enabled` / `disabled` / `adaptive` | 补上 `d` |
| `422 messages[0][0]: invalid type: map` | 用 `append(整个列表)` 把消息列表塞成了二维 | 每轮只 append 字典，不要中间变量 |
| `AttributeError: no attribute 'reasoning_content'` | 关闭思考时该字段不存在 | `getattr(delta, "reasoning_content", None)` |
| 流式拿不到 usage | 默认不返回 | 加 `stream_options={"include_usage": True}` |
| `IndexError: list index out of range` | 末块 `choices` 为空 | 先判 `chunk.usage`，再判 `chunk.choices` |
| 第二轮答非所问 | 忘了把 assistant 回复 append 回历史 | 检查 `stream_reply` 的返回值有没有被用上 |
| 输入 `clear` 反而更贵 | 没实现该命令，被当成普通问题发出去 | 在发请求前拦截命令词 |

## 实测数据

**多轮记忆验证**（`chat_cli.py`，System 提示 + 3 轮问答）：

| 轮次 | 提问 | 回答 | 输入 token | 历史条数 |
|---|---|---|---|---|
| 1 | 世界上最高的山是哪座 | 珠穆朗玛峰，8848.86 米 | 72 | 3 |
| 2 | 第二高的呢 | 乔戈里峰（K2），8611 米 | 152 | 5 |
| 3 | 那第三高的呢 | 干城章嘉峰，8586 米 | 206 | 7 |

输入 token 逐轮递增（72 → 152 → 206），证明历史确实在累积。

**成本参考**（周六空闲时段：输入 1 元/百万，输出 4 元/百万）：

| 场景 | 输入总量 | 约合 |
|---|---|---|
| 5 轮短对话 | 175 token | 0.0002 元 |
| 100 轮，每次答 20 字 | 约 4.6 万 token | 0.05 元 |
| 100 轮，每次答 300 字 | 约 230 万 token | 2.5 元 |

决定成本的不是轮数，而是**每轮回答的长度**——长回答会把历史撑大，后面每轮都在为它付费。

另：短对话测不出上下文缓存收益。实测 5 轮对话 `prompt_cache_hit_tokens` 全部为 0，前缀太短够不到缓存门槛，每轮都是全价。

## 待改进

- 会话持久化：退出后历史丢失，可以存成 JSON 续聊
- 多会话切换：现在只有一条对话线
- 向量检索记忆：历史超长时用检索代替全量拼接
- 异步输入：流式输出时无法中途打断

这些会分别在第 4 周（数据存储）、第 6 周（RAG）、第 8 周（Agent）逐步接触到。

## 本周回顾

第 3 周（12/10–12/13）从 HTTP 协议讲到能跑通一个 AI 应用：

```
HTTP 协议（报文结构、状态码）
  → requests（发请求、传参、超时处理）
    → DeepSeek API（鉴权、messages 结构、流式、思考模式）
      → CLI 聊天机器人（多轮 + 流式 + 异常 + 历史管理）
```

下一步是第 4 周：MySQL 与 SQL，为第 5 周的 FastAPI 和数据持久化打底。