import re
# 正则练习
# 1	从 "订单2026-11-28金额35.5元" 中提取日期 2026-11-28	\d、{n}
result1=re.search(r"\d{4}-\d{2}-\d{2}","订单2026-11-28金额35.5元")
if result1:
    info1=result1.group()
    print(info1)

# 2	从 "共消费35.5元，另有12元和208元" 中提取所有金额	findall、\d+\.?\d*
result2=re.findall(r"\d+\.?\d*?元","共消费35.5元，另有12元和208元")
if result2:
    for x in result2:
        print(x)

# 3	判断 "13812345678" 是不是合法手机号	^、$、[3-9]、{9}
phone_num="13812345678"
result3=re.findall(r"^1[3-9]\d{9}$",phone_num)
if result3:
    print(phone_num,"是合法手机号")
else:
    print(phone_num, "不是合法手机号")

# 4	从 <title>我的账单系统</title> 中提取标题文字	.*? 非贪婪、() 分组

result4=re.search(r"<title>(.*?)</title>","<title>我的账单系统</title>")
if result4:
    info4=result4.group(1)
    print(info4)

# 5	从 app.log 里提取所有时间戳（形如 2026-12-05 10:23:45）	综合运用
import csv
with open("G:\\Python-Project\\python-daily-exercise\\20261201\\app.log","r",encoding="utf-8") as f:
    content = f.read()
    result5=re.findall(r"\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}",content)
    if result5:
        for x in result5:
            print(x)