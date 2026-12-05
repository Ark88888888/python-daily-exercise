# 读 CSV + 用模型校验，分出合法/非法
import csv
from models import BillRecord
from pydantic import ValidationError


def parse_bills(csv_path: str) -> tuple[list[BillRecord], list[str]]:
    valid_records:list[BillRecord] = []
    errors:list[str]=[]
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                record = BillRecord(
                    date=row['日期'],
                    category=row['分类'],
                    amount=row['金额'],
                    note=row['备注'],
                )
                valid_records.append(record)
            except ValidationError as d:
                errors.append(str(d))
        return valid_records, errors

if __name__=='__main__':
    valid, invalid=parse_bills('记账.csv')
    print(f'合法{len(valid)}条:')
    for r in valid:
        print('     ',r)
    print(f'非法{len(invalid)}条:')
    for e in invalid:
        print('----')
        print(e)

