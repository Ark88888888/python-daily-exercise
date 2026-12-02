# ④秒转时分：输总秒数，输出“X 小时 Y 分 Z 秒”（用 // 和 %）
second=int(input("请输入总秒数:"))
x=second//3600
y=second%3600//60
z=second%60
print(f"{x}小时{y}分{z}秒")
