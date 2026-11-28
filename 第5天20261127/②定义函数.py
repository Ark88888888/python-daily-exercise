# 1. 定义一个函数:根据传入的底和高计算三角形面积的函数（三角形面积 =底*高/ 2）。
def triangle_area(b,h):
    """
    根据传入的底和高计算三角形面积
    :param b: 三角形的底
    :param h: 三角形的高
    :return: 三角形面积
    """
    return (b*h)/2

print(triangle_area(4,5))

# 2. 定义一个函数:计算传入的字符串中元音字母的个数（元音字母为 aeiouAEIOU）。
def count_aeiou(s):
    """
    计算传入的字符串中元音字母的个数（元音字母为 aeiouAEIOU）
    :param s: 字符串
    :return: 元音字母的个数
    """
    num = 0
    for i in s :
        if i in "aeiouAEIOU":
            num += 1
    return num

print(count_aeiou("nizhahaowariuoierafna"))

# 3.定义一个函数：计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分（保留1位小数），并返回。
def calc_score(score_list):
    """
    计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分
    :param score_list: 成绩列表
    :return: 最高分、最低分、平均分（保留1位小数）
    """
    max_score = max(score_list)
    min_score = min(score_list)
    avg_score = round(sum(score_list) / len(score_list),1)
    return max_score, min_score, avg_score

score_list = [744,658,642,425,359,645,612,325,398,411]
max_score, min_score, avg_score= calc_score(score_list)
print(max_score, min_score, avg_score)