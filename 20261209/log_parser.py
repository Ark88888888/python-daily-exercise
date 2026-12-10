import re
from collections import Counter
from pathlib import Path

TIME_RE = re.compile(r'\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d{3}')

def parse_line(line: str) -> dict | None:
    """解析一行，返回 {'time':..., 'level':..., 'message':...}；空行返回 None"""
    line = line.strip()
    if not line:
        return None
    parts = line.split(' | ', 2)
    if len(parts) < 3:
        return None
    time_str, level, message = parts
    if not TIME_RE.fullmatch(time_str):
        return None
    return {'time': time_str, 'level': level, 'message': message}


IP_RE = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
PHONE_RE = re.compile(r'\b1[3-9]\d{9}\b')
EMAIL_RE = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+')
AMOUNT_RE = re.compile(r'(?:amount|cost)=(\d+\.?\d*)')

def extract_entities(text: str) -> dict:
    """从消息里提取 ip / phone / email / amount，返回 {'ip':[...], 'phone':[...], ...}"""
    ips = IP_RE.findall(text)
    rest = IP_RE.sub(' ', text)          # IP 提完先抹掉，防止干扰后面
    return {
        'ip': ips,
        'phone': PHONE_RE.findall(rest),
        'email': EMAIL_RE.findall(rest),
        'amount': AMOUNT_RE.findall(text),
    }


def summarize(records: list[dict]) -> dict:
    """统计每个级别出现几次，返回 {'INFO': 6, 'WARNING': 2, 'ERROR': 2}"""
    return dict(Counter(r['level'] for r in records))


def report(records: list[dict]) -> None:
    """调整打印格式"""
    print("=" * 64)
    print(f"  解析成功 {len(records)} 行")
    print("=" * 64)

    stats = summarize(records)
    print("级别统计  " + " | ".join(f"{k} {v}" for k, v in stats.items()))

    merged = {"ip": [], "phone": [], "email": [], "amount": []}
    for r in records:
        for k, v in extract_entities(r["message"]).items():
            merged[k].extend(v)

    print("-" * 64)
    names = {"ip": "IP", "phone": "手机号", "email": "邮箱", "amount": "金额"}
    for k, name in names.items():
        vals = merged[k]
        body = ", ".join(vals) if vals else "无"
        print(f"{name} ({len(vals)})  {body}")

    total = sum(float(x) for x in merged["amount"])
    print(f"合计金额  {total:.2f} 元")

    print("-" * 64)
    for i, r in enumerate(records, 1):
        print(f"{i:>2}. [{r['level']:<7}] {r['time']}  {r['message']}")
    print("=" * 64)

def main() -> None:
    log_path = Path(__file__).with_name('sample_mixed.log')
    records = []
    with open(log_path, 'r', encoding='utf-8') as f:
        for line in f:
            d = parse_line(line)
            if d is not None:
                records.append(d)
    report(records)


if __name__ == '__main__':
    main()


