# ⑤简易计算器：输两个数和运算符（+ - * /），输出结果，除数为 0 时提示错误。
"""
a=int(input("输入第一个数:"))
b=input("输入运算符:")
c=int(input("输入第二个数:"))
if b=="+":
    print(a+c)
elif b=="-":
    print(a-c)
elif b=="*":
    print(a*c)
elif b == "/" and c!=0:
    print(a/c)
elif b=="/" and c==0:
    print("输入错误")
"""

a=int(input("输入第一个数:"))
b=input("输入运算符(+-*/):")
c=int(input("输入第二个数:"))
match b :
    case"+":
        print(a + c)
    case "-":
        print(a - c)
    case "*":
        print(a * c)
    case "/" if c!=0:   #if条件成立才匹配这个case
        print(a / c)
    case _ :
        print("输入错误")