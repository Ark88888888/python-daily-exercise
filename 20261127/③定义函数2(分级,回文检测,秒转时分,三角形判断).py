# 1.定义一个函数，根据传入的分数，计算对应的分数等级并返回。
# 分数 >= 90:A
# 分数 >= 75:B
# 分数 >= 60: C
# 分数 < 60: D
def level(score):
    """
    根据传入的分数，计算对应的分数等级
    (分数 >= 90:A    分数 >= 75:B  分数 >= 60: C    分数 < 60: D)
    :param score: 分数
    :return: 分数等级
    """
    if score  >= 90:
        return "A"
    elif 75 <= score < 90:
        return "B"
    elif 60 <= score < 75:
        return "C"
    elif score < 60:
        return "D"

print(level(98))

# 2.定义一个函数，用于判断一个字符串是否是回文串，返回bool值。
# 把字符串反转，如果和原字符串相同，就是回文串。（如:"level","radar","黄山落叶松叶落山黄"）
def huiwen(s):
    """
    判断一个字符串是否是回文串
    :param s: 字符串
    :return: 判断结果
    """
    s1=str()
    for i in s:
        s1 = i + s1
    if s1==s:
        return True
    else:
        return False

print(huiwen("黄山落叶松叶落山黄"))

# 3.定义一个函数:完成时间转换功能，将传入的秒转换为小时、分钟、秒。
def transform_time(t):
    """
    将传入的秒转换为小时、分钟、秒
    :param t: 秒数
    :return: 小时、分钟、秒
    """
    hour=t // 3600
    minute=t % 3600 // 60
    second=t % 60
    return f"{hour}小时{minute}分钟{second}秒"

print(transform_time(9801))

# 4.定义一个函数:根据传入的三角形三个边的边长，判定三角形的类型（等边、等腰、普通，或者不能构成三角形）。
def triangle_decision(a,b,c):
    """
    根据传入的三角形三个边的边长，判定三角形的类型（等边、等腰、普通，或者不能构成三角形)
    :param a: 第一条边长
    :param b: 第二条边长
    :param c: 第三条边长
    :return: 三角形的类型
    """
    if a+b>c or a+c>b or b+c>a:
        if a==b==c:
            return "等边三角形"
        elif a==b or a==c or b==c:
            return "等腰三角形"
        else:
            return "普通三角形"
    else:
        return "不能构成三角形"

print(triangle_decision(3,9801,9801))