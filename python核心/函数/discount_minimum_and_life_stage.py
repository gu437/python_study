"""
参照下列代码，定义函数，计算折扣。
account_type = input("请输入账户类型：")
money = float(input("请输入消费金额："))
if account_type == "vip":
    if money < 500:
        print("享受85折扣")
    else:
        print("享受8折扣")
else:
    if money > 800:
        print("享受9折扣")
    else:
        print("原价购买")
"""
def calculate_the_discount(account_type,money):
#    account_type = input("请输入账户类型：")
#    money = float(input("请输入消费金额："))
    """
    计算折扣
    :param account_type:    str类型，账户类型
    :param money:   float类型，消费金额
    :return: float类型，折扣
    """
    if account_type == "vip":
        if money < 500:
            return 0.85
        return 0.8
    if money > 800:
        return 0.9
    return 1

discount=calculate_the_discount("vip",float(32))
print(discount)

#直接最简，上if推导式
def get_discount(account_type, money):
    """
    计算折扣
    :param account_type:    str类型，账户类型
    :param money:   float类型，消费金额
    :return: float类型，折扣
    """
    if account_type == "vip":
        return 0.85 if money < 500 else 0.8
    return 0.9 if money > 800 else 1

print(get_discount("vip", 1000))

print("=============================================================")

"""
4. 定义函数，在列表中获取最小值
list01 = [170, 160, 180, 165]
min_value = list01[0]
for i in range(1, len(list01)):
    if min_value > list01[i]:
        min_value = list01[i]
print(min_value)
"""
list01 = [170, 160, 180, 165]
def get_the_minimum_value(min_value):
    #    min_value = list01[0]
    """
    在列表中获取最小值
    :param min_value: list类型，被假设列表中最小的数
    :return: int类型，列表中实际最小的数
    """
    for i in range(1, len(list01)):
        if min_value > list01[i]:
            min_value = list01[i]
    return  min_value
minimum_value=get_the_minimum_value(list01[1])
print(minimum_value)

print("=============================================================")

"""
5. 创建函数，根据年龄计算人生阶段
age = int(input("请输入年龄："))
if age <= 6:
    print("童年")
elif age <= 17: # 程序能执行到本行，说明age一定
    print("少年")
elif age <= 40:
    print("青年")
elif age <= 65:
    print("中年")
else:
    print("老年")
"""

def calculating_life_stages(age):
#    age = int(input("请输入年龄："))
    """
    根据年龄计算人生阶段
    :param age: int类型，年龄
    :return:    str类型，人生阶段
    """
    if age <= 6:return "童年"
    if age <= 17:return "少年"
    if age <= 40:return "青年"
    if age <= 65:return "中年"
    return "老年"
life_stage=calculating_life_stages(66)
print(life_stage)





















