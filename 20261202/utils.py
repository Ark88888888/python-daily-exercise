import logging
import sys

def check(key,reader):
    if key not in reader.fieldnames:
        logging.error('CSV 缺少列：%s，实际表头：%s', key, reader.fieldnames)
        sys.exit(1)

    bad_count = 0
    valid = []
    for row in reader:
        s = row[key].strip()
        if not s:
            logging.warning('%s缺失，跳过该行：%s', key, row)
            bad_count += 1
            continue

        try:
            amount = float(s)  # 转不成数字会报 ValueError
        except ValueError:
            logging.warning('%s不是数字：%s', key, row)
            bad_count += 1
            continue
        row[key] = amount
        valid.append(row)
    return valid, bad_count