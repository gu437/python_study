"""
    属性——标准
"""


class Wife:
    def __init__(self, name="", age=0):
        self.name = name
        # 当存在属性时，本行代码访问的是属性
        self.age = age

    # 读取
    @property #age=property(age)
    def age(self):
        return self.__age

    # 修改
    @age.setter#age=age.setter(age)
    def age(self, value):
        if value >= 80:
            value = 80
        elif value <= 20:
            value = 20
        # 私有的实例变量
        self.__age = value

a_ke = Wife("阿珂", 30)
a_ke.age = 200  # a_ke.set_age(200)
print(a_ke.name)
print(a_ke.age)  # print(a_ke.get_age())
