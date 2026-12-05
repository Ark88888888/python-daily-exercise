# 入口：把上面串起来
from parser import parse_bills
from analysis import total_amount,category_share,top_n

def main() -> None:
    # 1. parse_bills 拿到合法记录和错误
    valid, invalid = parse_bills('记账.csv')

    # 2. 打印总支出、分类占比、Top3
    print('总支出:', total_amount(valid))
    print('分类占比:', category_share(valid))
    print('Top3:', top_n(valid))
    print()

    # 3. 打印非法数据的错误信息
    print(f'非法{len(invalid)}条:')
    for e in invalid:
        print('----')
        print(e)

if __name__ == '__main__':
    main()
