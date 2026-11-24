# ③圆面积：输半径，输出面积 πr² 和周长 2πr（math.pi，保留 2 位小数）
r=float(input("输入圆的半径:"))
import math     #导入math模块
print(f"圆的面积是{math.pi*r*r:.2f},圆的周长是{2*math.pi*r:.2f}")
