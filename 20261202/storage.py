import logging
import sys

def set_logging():
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s | %(levelname)s | %(message)s',
        filename='app.log',
        filemode='w',
        encoding='utf-8',
    )


from pathlib import Path

def try_open(filename):
    if not Path(filename).exists():
        logging.error('账单文件不存在：%s', filename)
        sys.exit(1)



def printtxt(a:float,b1,b2,b3,b4,top,bad_count):
    with open('result.txt', 'w', encoding='utf-8') as f:
        f.write(f"""
月度总支出:{a}
各分类占比:交通{b1}%, 
         购物{b2}%, 
         餐饮{b3}%, 
         其他{b4}%
TOP3消费:{top}
脏数据条数: {bad_count}
""")