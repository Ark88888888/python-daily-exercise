# 定义一个函数，用于根据传入的批商品信息（商品名、价格、数量）、优惠（优惠券、积分抵扣）、运费信息计算订单的总金额。
# 具体规则如下：
# ·优惠券需要商品金额满5000才可以使用，且优惠券金额不能超过商品总价。
# •积分抵扣需要商品总金额满5000才可以使用，100积分抵扣1元（且抵扣金额不能超过商品总价，积分只能整百抵扣）。

def calc_order(*args,coupon=0,integral=0,shipping_fee=0):
    """
    根据传入的批商品信息（商品名、价格、数量）、优惠（、抵扣）、计算订单的总金额
    :param args: 商品信息（商品名、价格、数量）
    :param coupon: 优惠券
    :param integral: 积分
    :param shipping_fee: 运费
    :return: 订单总金额
    """
    order_amount = 0
    for goods in args :
        order_amount = goods[1]*goods[2] +order_amount
    if order_amount >= 5000 and order_amount >= coupon:
        order_amount -= coupon
    if order_amount >= 5000 :
        order_amount -= integral//100
        if order_amount < 0:
            order_amount = 0
    order_amount += shipping_fee
    return order_amount


cost=calc_order(("苹果",26,100),("牙刷",5,2000),coupon=99,integral=30000001,shipping_fee=1)
print(cost)

