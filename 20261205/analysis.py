# 统计分析：总支出、分类占比、Top3
from collections import defaultdict
from models import BillRecord
from parser import parse_bills

def total_amount(records: list[BillRecord]) -> float:
    """所有金额求和"""
    return sum(i.amount for i in records)

def category_share(records: list[BillRecord]) -> dict[str, float]:
    """返回 {分类: 占比百分比}，用 defaultdict 累加，不要写四个硬编码变量"""
    total_cost=total_amount(records)
    cate_cost:defaultdict[str,float]=defaultdict(float)
    for r in records:
        cate_cost[r.category.value] += r.amount
    return {cate: round(cost / total_cost * 100, 1) for cate, cost in cate_cost.items()}

def top_n(records: list[BillRecord], n: int = 3) -> list[BillRecord]:
    """按金额降序取前 n 条，用 sorted + lambda"""
    return sorted(records, key=lambda r: r.amount, reverse=True)[:n]

#测试
if __name__ == '__main__':
    valid, invalid = parse_bills('记账.csv')
    print('总支出:', total_amount(valid))
    print('分类占比:', category_share(valid))
    print('Top3:', top_n(valid))

