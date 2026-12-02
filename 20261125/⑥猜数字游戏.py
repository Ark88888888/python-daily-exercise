"""
1. 系统随机生成一个随机数
2.用户根据提示猜数字，并将所猜的数字输入系统
3.如果猜错，系统给出提示是猜大了，还是猜小了，然后继续输入猜的数字
4.如果猜对，系统自动退出，游戏结束
"""

import random
random_num=random.randint(1,100)
c=0
while c!=random_num:
    c=int(input("请输入一个数字:"))
    if c==random_num:
        print("恭喜您,猜对了,666")
        print(f"系统生成的随机数是{random_num}")
        break
    elif c>random_num:
        print("您输入的数字太大了!")
    elif c<random_num:
        print("您输入的数字太小了!")