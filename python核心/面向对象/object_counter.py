"""
练习：创建对象计数器，统计构造函数执行的次数，使用类变量实现并画出内存图。
"""


class wife:
    quantity=0
    @classmethod
    def __init__(cls,name):
        cls.name=name
        cls.quantity+=1

    @classmethod
    def print_count(cls):
        print(f"总共娶了{cls.quantity}个老婆")

# 每个对象存储一份实例变量
# 类中存储一份类变量
w01 = wife("双儿")
w02 = wife("阿珂")
w03 = wife("苏荃")
w04 = wife("丽丽")
w05 = wife("芳芳")
wife.print_count()# 总共娶了5个老婆
