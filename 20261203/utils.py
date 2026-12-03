# utils.py
def parse_amount(s):
    """金额字符串转 float；空值或非数字返回 None"""
    s = s.strip()
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None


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
