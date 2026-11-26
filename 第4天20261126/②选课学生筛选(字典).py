# 根据提供的班级学生的选课情况，完成如下需求：
# 1.找出同时选修了法语和艺术的学生
# 2.找出同时选修了所有四门课程的学生
# 3.找出选修了足球，但是没有选修篮球的学生
# 4. 统计每一个学生选修的课程数量
#选修足球学生名单
football_set ={"王林","曾牛","徐立国","遁天","天运子","韩立","厉飞雨","乌丑","紫灵"}
#选修篮球学生名单
basketball_set ={"张铁","墨居仁","王林","姜老道","曾牛","王蝉","韩立","天运子","李化元","厉飞雨","云露"}
#选修法语学生名单
french_set={"许木","王卓","十三","虎咆","姜老道","天运子","红蝶","厉飞雨","韩立","曾牛"}
#选修艺术学生名单
art_set = { "遁天","天运子","韩立","虎咆","姜老道","紫灵"}


# 1.找出同时选修了法语和艺术的学生
# 方式一:
print(f"同时选修了法语和艺术的学生: {french_set.intersection(art_set)}")
# 方式二:&与
print(f"同时选修了法语和艺术的学生: {french_set & art_set}")
print()

# 2.找出同时选修了所有四门课程的学生
# 方式一:
a=football_set.intersection(basketball_set).intersection(french_set).intersection(art_set)
print(f"同时选修了所有四门课程的学生: {a}")
# 方式二:&与 --> 交集
print(f"同时选修了所有四门课程的学生: {football_set & basketball_set & french_set & art_set}")
print()

# 3.找出选修了足球，但是没有选修篮球的学生
# 方式一:
print(f"选修了足球，但是没有选修篮球的学生: {football_set.difference(basketball_set)}")
# 方式二: - --> 差集
print(f"选修了足球，但是没有选修篮球的学生: {football_set-basketball_set}")
# 方式二: 集合推导式 --> 语法: {要添加的数据 for s in set1 if 条件)
b={s for s in football_set if s not in basketball_set}
print(f"选修了足球，但是没有选修篮球的学生: {b}")
print()

# 4. 统计每一个学生选修的课程数量
#all_student=football_set.union(basketball_set).union(french_set).union(art_set)
all_student_set = football_set | basketball_set | french_set | art_set    #| -->并集
all_student_list=(*football_set, *basketball_set, *french_set, *art_set)
for s in all_student_set:
    print(f"{s}选修了{all_student_list.count(s)}门课程")