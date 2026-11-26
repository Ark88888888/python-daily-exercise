# 开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询功能。系统使用字典结构存储商品数据，通过控制台菜单与用户交互。具体功能如下：
# 1. 添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
# 2. 修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
# 3. 删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
# 4. 查询购物车:将购物车中的商品信息展示出来，格式为:"商品名称：×××，商品价格：xXx，商品数量：××x"。
# 5. 退出购物车
from wsgiref.util import setup_testing_defaults

print("欢迎使用购物车管理系统！")
print("""
    ########## 购物车系统 ##########
    #        1. 添加购物车         #
    #        2. 修改购物车         #
    #        3. 删除购物车         #
    #        4. 查询购物车         #
    #        5. 退出购物车         #
    ##############################
    """)
shopping_cart = dict()
while True:
    choice=input("请选择要执行的操作（1-5）:")
    match choice :
        case "1":     # 添加购物车
            goods_name=input("请输入商品名称:")
            if goods_name in shopping_cart:
                print("商品已存在,请重新选择")
            else:
                goods_price=float(input("请输入商品价格:"))
                goods_num=int(input("请输入商品数量:"))
                shopping_cart[goods_name]={"价格":goods_price,"数量":goods_num}
                print("该商品已加入购物车")
        case "2":     #修改购物车
            goods_name = input("请输入要修改商品名称:")
            if goods_name not in shopping_cart.keys():
                print("该商品不存在,请重新选择")
            else:
                goods_price = float(input("请输入商品价格:"))
                goods_num = int(input("请输入商品数量:"))
                shopping_cart[goods_name] = {"价格":goods_price,"数量":goods_num}
                print("购物车中的该商品已修改")
        case "3":     #删除购物车
            goods_name = input("请输入要删除商品名称:")
            if goods_name not in shopping_cart.keys():
                print("该商品不存在,请重新选择")
            else:
                del shopping_cart[goods_name]
                print("购物车中的该商品已删除")
        case "4":     #查询购物车
            #存储结构 shopping_cart ={goods_name,{"价格":goods_price,"数量":goods_num}}
            for goods_name in shopping_cart.keys():
                print(f"商品名称:{goods_name}, 商品价格:{shopping_cart[goods_name]["价格"]}, 商品数量:{shopping_cart[goods_name]["数量"]}")
        case "5" :    #退出购物车
            print("已退出购物车")
            break
        case _ :
            print("输入错误,请重新输入!")
