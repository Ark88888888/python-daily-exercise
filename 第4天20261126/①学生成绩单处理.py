# 根据提供的学生成绩单，完成如下需求：
# 1. 计算每个学生的总分、各科平均分，然后一并输出出来。
# 2.统计各科成绩的最低分、最高分、平均分，并输出。
# 3. 查找成绩优秀（平均分大于90）的学生，并输出。

students = [
    ("S001", "王林", 85, 92, 78),
    ("S002", "李慕婉", 92, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周轶", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "通天", 66, 59, 72),
]
# 1. 计算每个学生的总分、各科平均分
print("学号\t\t姓名\t\t语文\t\t数学\t\t英语\t\t总分\t\t平均分")
# 方式一
# for s in students:
#     total=s[2]+s[3]+s[4]
#     avg=total/3
#     print(f"{s[0]} \t {s[1]} \t {s[2]} \t {s[3]} \t {s[4]} \t {total} \t {avg:.1f}")

# 方式二:元组解包
for id,name,yuwen,shuxue,yingyu in students:
    total=yuwen+shuxue+yingyu
    avg=total/3
    print(f"{id} \t {name} \t {yuwen} \t {shuxue} \t {yingyu} \t {total} \t {avg:.1f}")

print()

# 2.统计各科成绩的最低分、最高分、平均分
yuwen_score = [s[2] for s in students]
shuxue_score = [s[3] for s in students]
yingyu_score = [s[4] for s in students]
print(f"语文的最低分是{min(yuwen_score)},最高分是{max(yuwen_score)},平均分是{sum(yuwen_score)/len(yuwen_score)}")
print(f"数学的最低分是{min(shuxue_score)},最高分是{max(shuxue_score)},平均分是{sum(shuxue_score)/len(shuxue_score)}")
print(f"英语的最低分是{min(yingyu_score)},最高分是{max(yingyu_score)},平均分是{sum(yingyu_score)/len(yingyu_score)}")
print()

# 3. 查找成绩优秀（平均分大于90）的学生
print("成绩优秀（平均分大于90）的学生名单: ")
# 方式一:
# for s in students:
#     total = s[2] + s[3] + s[4]
#     avg = total / 3
#     if avg>90:
#         print(f"学号{s[0]}, 姓名{s[1]}, 平均分{avg:.1f}")

# 方式二:元组解包
for id,name,yuwen,shuxue,yingyu in students:
    total=yuwen+shuxue+yingyu
    avg=total/3
    if avg>90:
        print(f"学号{id}, 姓名{name}, 平均分{avg:.1f}")