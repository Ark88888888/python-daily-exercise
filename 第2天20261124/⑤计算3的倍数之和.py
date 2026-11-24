#计算100~500之间所有3的倍数的数字之和
total=0
for a in range(100,501):
    if a%3 == 0:
        total += a
else:
    print(f"100~500之间所有3的倍数的数字之和是{total}")