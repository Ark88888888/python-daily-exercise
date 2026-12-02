"""
根据输入的数字,打印对应的数字金字塔
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
1 2 3 4 5 6
"""
a=int(input("请输入数字金字塔的高度:"))
for i in range(1,a+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()