import csv
import logging
import utils
import storage

if __name__ == '__main__':

    storage.set_logging()

    storage.try_open('记账.csv')

    f=open('记账.csv', 'r', encoding='utf-8')
    with f:
        reader = csv.DictReader(f)

        valid, bad_count=utils.check('金额',reader)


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

        # Top 消费：按金额降序取前 3
        top = sorted(valid, key=lambda r: r['金额'], reverse=True)[:3]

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

    storage.printtxt(all_cost,jiaotong,gouwu,canyin,other,top,bad_count)

