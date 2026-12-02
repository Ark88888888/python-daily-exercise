#计算1~100之间所有奇数之和
total=0
for a in range(1,101):
    if a % 2 == 1:
        total += a
else:
    print(f"1~100之间所有奇数之和是{total}")