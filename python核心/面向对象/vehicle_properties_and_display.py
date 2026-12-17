"""
在继承关系中体会属性和内置可重写函数
    -- 限制速度和充电功率的取值范围
    -- 直接打印对象,格式如下:
        XX的速度是XX
        XX的速度是XX,电池容量是XX,充电功率是XX
父类：车(品牌，速度)
            0-120
创建子类：电动车(电池容量,充电功率)
                    180-220

"""
class Car:
    def __init__(self,brand="",speed=0):
        self.brand=brand
        self.speed=speed

    @property
    def brand(self):
        return self.__brand

    @brand.setter
    def brand(self,value):
        if value >= 80:
            value = 80
        elif value <= 20:
            value = 20
        # 私有的实例变量
        self.__brand = value

    @property
    def speed(self):
        return self.__speed

    @speed.setter
    def speed(self,value):
        if value >= 80:
            value = 80
        elif value <= 20:
            value = 20
        # 私有的实例变量
        self.__speed = value



# 创建子类：电动车(电池容量,充电功率)
#                     180-220




"""
重构员工管理系统
    -- 直接打印员工对象,重写__str__
    -- 通过remove删除员工对象,重写__eq__
    -- 通过sort排序,重写__gt__
"""