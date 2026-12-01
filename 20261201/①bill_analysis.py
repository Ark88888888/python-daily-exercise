import csv
import logging
import sys

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s | %(levelname)s | %(message)s',
    filename='app.log',
    filemode='w',
    encoding='utf-8',
)

try:
    f = open('记账.csv', 'r', encoding='utf-8')
except FileNotFoundError:
    logging.error('账单文件不存在：记账.csv')
    sys.exit(1)

with f:
    reader = csv.DictReader(f)
    valid = []  # 合法记录
    bad_count = 0  # 脏数据计数
    # print(type(reader))

    for row in reader:
        s = row['金额'].strip()
        if not s:
            logging.warning('金额缺失，跳过该行：%s', row)
            bad_count += 1
            continue

        try:
            amount = float(s)  # 转不成数字会报 ValueError
        except ValueError:
            logging.error("金额不是数字%s", row)
            bad_count += 1
            continue
        row['金额'] = amount
        valid.append(row)
        # print(valid)

    # 分类占比：按分类累加
    jiaotong_cost = 0
    gouwu_cost = 0
    canyin_cost = 0
    other_cost = 0
    for row in valid:
        if row['分类'] == '交通':
            jiaotong_cost += row['金额']
        elif row['分类'] == '购物':
            gouwu_cost += row['金额']
        elif row['分类'] == '餐饮':
            canyin_cost += row['金额']
        else:
            other_cost += row['金额']

    # 月度支出：合法金额累加
    all_cost=jiaotong_cost + gouwu_cost + canyin_cost + other_cost
    # print(f"月度总支出:{all_cost}")
    # print(f"各分类占比:交通{jiaotong_cost/all_cost:.2f}, 购物{gouwu_cost/all_cost:.2f}, 餐饮{canyin_cost/all_cost:.2f}, 其他{other_cost/all_cost:.2f}")

    # Top 消费：按金额降序取前 3
    top = sorted(valid, key=lambda r: r['金额'], reverse=True)[:3]
    # list1 = [items['金额'] for items in valid]
    # list1.sort(reverse=True)
    # for row in valid:
    #     if row['金额']==list1[0]:
    #         TOP1=row
    #     elif row['金额']==list1[1]:
    #         TOP2=row
    #     elif row['金额']==list1[2]:
    #         TOP3=row

    # 各分类占比: 交通
    try:
        jiaotong=round(jiaotong_cost / all_cost*100,1)
        gouwu=round(gouwu_cost / all_cost*100,1)
        canyin=round(canyin_cost / all_cost*100,1)
        other=round(other_cost / all_cost*100,1)
    except ZeroDivisionError:
        logging.exception("总金额为零%s不能计算", row)
        jiaotong = "/"
        gouwu = "/"
        canyin = "/"
        other = "/"

    with open('result.txt', 'w', encoding='utf-8') as f:
        f.write(f"""
月度总支出:{all_cost}
各分类占比:交通{jiaotong}%, 
         购物{gouwu}%, 
         餐饮{canyin}%, 
         其他{other}%
TOP3消费:{top}
脏数据条数: {bad_count}
""")




