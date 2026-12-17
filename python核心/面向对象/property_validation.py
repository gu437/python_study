"""
    属性-原理
        目的:保护类中数据,在有效范围内.
"""


class Wife:
    def __init__(self, name="", age=0):
        self.name = name
        self.set_age(age)

    # 修改
    def set_age(self, value):
        if value >= 80:
            value = 80
        elif value <= 20:
            value = 20
        # 私有的实例变量
        self.__age = value

    # 读取
    def get_age(self):
        return self.__age


a_ke = Wife("阿珂", 30)
# a_ke.age = 200
# a_ke.set_age(200)
print(a_ke.name)
# print(a_ke.age)
print(a_ke.get_age())

# ================================================================
"""
    属性
        本质：建立了实例变量与读写方法的关联关系
"""


class Wife:
    def __init__(self, name="", age=0):
        self.name = name
        # 当存在属性时，本行代码访问的是属性
        self.age = age

    # 修改
    def set_age(self, value):
        if value >= 80:
            value = 80
        elif value <= 20:
            value = 20
        # 私有的实例变量
        self.__age = value

    # 读取
    def get_age(self):
        return self.__age

    age = property(get_age, set_age)


a_ke = Wife("阿珂", 30)
a_ke.age = 200  # a_ke.set_age(200)
print(a_ke.name)
print(a_ke.age)  # print(a_ke.get_age())
