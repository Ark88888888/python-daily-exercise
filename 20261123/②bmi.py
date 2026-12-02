# ②BMI：输身高（米）和体重（公斤），输出 BMI（保留 1 位小数）和# 等级（偏瘦 <18.5、正常 18.5–24、偏胖 24–28、肥胖 ≥28）
height=float(input("输入身高(米):"))
weight=float(input("输入体重(公斤):"))
bmi=weight/(height*height)
if bmi<18.5:
    print(f"BMI是{bmi:.1f},偏瘦")
elif 18.5<= bmi < 24:
    print(f"BMI是{bmi:.1f},正常")
elif 24 <= bmi < 28:
    print(f"BMI是{bmi:.1f},偏胖")
else:
    print(f"BMI是{bmi:.1f},肥胖")
