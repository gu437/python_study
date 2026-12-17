"""
练习：创建手机类，实例化两个对象并调用其函数，最后画出内存图。

	数据：品牌、价格、颜色

	行为：通话
"""

class Cell_phone:
    def __init__(self,brand,price,color):
        self.brand=brand
        self.price=price
        self.color=color

    def call(self):
        print(self.brand,"打电话")

huawei=Cell_phone("华为",9999,"黑")

oppo=Cell_phone("oppo",8888,"蓝")


huawei.call()
oppo.call()




















