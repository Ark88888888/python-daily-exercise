"""
需求：根据输入的用户名密码执行登录操作，具体要求如下：
1.正确的用户名和密码为admin/666888、zhangsan/123456、taoge/888666
2，输入用户名和密码进行登录，直到登录成功，程序结束运行；如果登录失败，则继续输入用户名和密码进行登录D
3. 输入的用户名和密码不能为空！
4. 登录成功：输出"登录成功，进入B站首页~"
5.登录失敷：输出"用户名或密码错误，请重新输入！"
6.5次登录机会,输入错误5次,不允许再操作了
"""
a=1
while a <= 5 :
    account = input("请输入用户名:")
    password = input("请输入密码:")
    if account=="" or password=="":
        print(f"输入的用户名和密码不能为空！您已输入错误{a}次,还有{5-a}次机会！请重新输入")
        a += 1
        continue    #中断本次循环,直接进入下一次循环
    if account=="admin" and password=="666888":
        print("登录成功，进入B站首页~")
        break   #表示结束跳出循环
    elif account=="zhangsan" and password=="123456":
        print("登录成功，进入B站首页~")
        break
    elif account=="taoge" and password=="888666":
        print("登录成功，进入B站首页~")
        break
    elif a<5:
        print(f"用户名或密码错误，您已输入错误{a}次,还有{5-a}次机会！请重新输入")
        a += 1
    else:
        print("您已输入错误5次,禁止再次输入")
        break
        