"""
面向过程转换为面向对象
"""

"""
# 商品列表
list_commodity_infos = [
    {"cid": 1001, "name": "屠龙刀", "price": 10000},
    {"cid": 1002, "name": "倚天剑", "price": 10000},
    {"cid": 1003, "name": "金箍棒", "price": 52100},
    {"cid": 1004, "name": "口罩", "price": 20},
    {"cid": 1005, "name": "酒精", "price": 30},
]

# 订单列表
list_orders = [
    {"cid": 1001, "count": 1},
    {"cid": 1002, "count": 3},
    {"cid": 1005, "count": 2},
]

#打印商品信息
def print_single_commodity(commodity):
    print(f"编号:{commodity['cid']},商品名称:{commodity['name']},商品单价:{commodity['price']}")

# 1. 定义函数,打印所有商品信息,格式：商品编号xx,商品名称xx,商品单价xx.
def print_commodity_infos():
    for commodity in list_commodity_infos:
        print_single_commodity(commodity)

# 2. 定义函数,打印商品单价小于2万的商品信息
def print_price_in_2w():
    for commodity in list_commodity_infos:
        if commodity["price"] < 20000:
            print_single_commodity(commodity)

# 3. 定义函数,打印所有订单中的商品信息
def print_order_infos():
    for order in list_orders:
        for commodity in list_commodity_infos:
            if order["cid"] == commodity["cid"]:
                print(f"商品名称{commodity['name']},商品单价:{commodity['price']},数量{order['count']}.")
                break # 跳出内层循环

# 4. 查找最贵的商品(使用自定义算法,不使用内置函数)
def commodity_max_by_price():
    max_value = list_commodity_infos[0]
    for i in range(1, len(list_commodity_infos)):
        if max_value["price"] < list_commodity_infos[i]["price"]:
            max_value = list_commodity_infos[i]
    return max_value

# 5. 根据单价对商品列表降序排列
def descending_order_by_price():
    for r in range(len(list_commodity_infos) - 1):
        for c in range(r + 1, len(list_commodity_infos)):
            if list_commodity_infos[r]["price"] < list_commodity_infos[c]["price"]:
                list_commodity_infos[r], list_commodity_infos[c] = list_commodity_infos[c], list_commodity_infos[r]
"""

class commodity:
    # 商品列表类
    def __init__(self, cid="", name="", price=""):
        self.cid=cid
        self.name=name
        self.price=price
class orders:
    # 订单列表
    def __init__(self, cid="", count=""):
        self.cid=cid
        self.count=count

#创建商品列表
list_commodity_infos=[
    commodity(1001,"屠龙刀",10000),
    commodity(1002,"倚天剑",10000),
    commodity(1003,"金箍棒",52100),
    commodity(1004,"口罩",20),
    commodity(1005,"酒精",30)
]

#创建订单列表
list_orders=[
    orders(1001,1),
    orders(1002,3),
    orders(1005,2)
]
#打印商品信息
def print_single_commodity(commodity):
    print(f"编号:{commodity.cid},商品名称:{commodity.name},商品单价:{commodity.price}")
    #在此处可以传定义好的列表如list_commodity_infos[0]

# 1. 定义函数,打印所有商品信息,格式：商品编号xx,商品名称xx,商品单价xx.
def print_commodity_infos():
    for commodity in list_commodity_infos:
        print_single_commodity(commodity)

# 2. 定义函数,打印商品单价小于2万的商品信息
def print_price_in_2w():
    for commodity in list_commodity_infos:
        if commodity.price < 20000:
            print_single_commodity(commodity)

# 3. 定义函数,打印所有订单中的商品信息
def print_order_infos():
    for order in list_orders:
        for commodity in list_commodity_infos:
            if order.cid == commodity.cid:
                print(f"商品名称{commodity.name},商品单价:{commodity.price},数量{order.count}.")
                break # 跳出内层循环

# 4. 查找最贵的商品(使用自定义算法,不使用内置函数)
def commodity_max_by_price():
    max_value = list_commodity_infos[0]
    for i in range(1, len(list_commodity_infos)):
        if max_value.price < list_commodity_infos[i].price:
            max_value = list_commodity_infos[i]
    return max_value

# 5. 根据单价对商品列表降序排列
def descending_order_by_price():
    for r in range(len(list_commodity_infos) - 1):
        for c in range(r + 1, len(list_commodity_infos)):
            if list_commodity_infos[r].price < list_commodity_infos[c].price:
                list_commodity_infos[r], list_commodity_infos[c] = list_commodity_infos[c], list_commodity_infos[r]

#--------------------------函数调用----------------------
print_single_commodity(list_commodity_infos[0])

print("--------------------------------------------------")

print_commodity_infos()

print("--------------------------------------------------")

print_price_in_2w()

print("--------------------------------------------------")

print_order_infos()

print("--------------------------------------------------")

a=commodity_max_by_price()
print(a.__dict__)

print("--------------------------------------------------")

descending_order_by_price()
for i in list_commodity_infos:
    print(i.__dict__)

print("===================================================================")
"""
    说出程序执行结果.
"""

def func01(list_target):
    print(list_target) # ?
#传什么打什么

def func02(*args):
    print(args) # ?
#将传入的多个数据打印成元组输出

def func03(*args, **kwargs):
    print(args) # ?
    print(kwargs) # ?
#通过关键字传参后打印args为元组形式，打印kwargs为字典形式

def func04(p1, p2, *, p4, **kwargs):
    print(p1) # ?
    print(p2) # ?
    print(p4) # ?
    print(kwargs) # ?
#p1、p2正常传参打印，*后的形参必须以关键字传参然后p4正常打印，kwargs将传入的数据打印为字典

func01([1, 2, 3])
#[1,2,3]
func02(*[1, 2, 3])
#(1,2,3)
func03(1, 2, 3, a=4, b=5, c=6)
#(1,2,3)
#{"a"=4,"b"=5,"c"=6}
func04(10, 20, p4 = 30, p5 = 40)
#10
#20
#30
#{"p5"=40}