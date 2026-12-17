# 商品字典
dict_commodity_infos = {
    1001: {"name": "屠龙刀", "price": 10000},
    1002: {"name": "倚天剑", "price": 10000},
    1003: {"name": "金箍棒", "price": 52100},
    1004: {"name": "口罩", "price": 20},
    1005: {"name": "酒精", "price": 30},
}
# 订单列表
list_orders = [
    {"cid": 1001, "count": 1},
    {"cid": 1002, "count": 3},
    {"cid": 1005, "count": 2},
]
# 1. 定义函数，打印所有商品信息，
def product_information():
    """
    打印所有商品信息
    :return: str类型，打印出商品信息
    """
    for cid, info in dict_commodity_infos.items():
        print("商品编号%d, 商品名称%s, 商品单价%d." % (cid, info["name"], info["price"]))

# 2. 定义函数，打印单价大于10000的商品信息，
def looking_for_values_greater_than_10000():
    """
    打印单价大于10000的商品信息
    :return:    str类型，打印单价大于10000的商品信息
    """
    for cid, info in dict_commodity_infos.items():
        if info["price"] > 10000:
            print("商品编号%d, 商品名称%s, 商品单价%d." % (cid, info["name"], info["price"]))

# 3. 定义函数，查找数量最多的订单(使用自定义算法,不使用内置函数)
def find_the_order_with_the_largest_quantity():
    """
    查找数量最多的订单
    :return:    dict类型：订单数量最多的列表元素
    """
    max_value = list_orders[0]
    for i in range(1, len(list_orders)):
        if max_value["count"] < list_orders[i]["count"]:
            max_value = list_orders[i]
    return max_value

# 4. 定义函数，根据购买数量对订单列表降序(大->小)排列
def sort_the_order_list_in_descending_order():
    for r in range(len(list_orders) - 1):
        for c in range(r + 1, len(list_orders)):
            if list_orders[r]["count"] < list_orders[c]["count"]:
                list_orders[r], list_orders[c] = list_orders[c], list_orders[r]

#----------------------调用函数-------------------------------------
product_information()
print("=====================================================")

looking_for_values_greater_than_10000()
print("=====================================================")

max_list=find_the_order_with_the_largest_quantity()
print(max_list)
print("=====================================================")

sort_the_order_list_in_descending_order()
print(list_orders)
























































