"""
    复习-属性
        1. 作用:保护数据有效性
    属性各种写法
        读写属性
        只读属性
        只写属性（仅供了解）
"""
# 写法1:读写属性
#       在实例变量读写过程中进行控制(数据验证,修改)
#快捷键：props + 加回车
class Wife:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    @property  # age = property( age )
    def age(self):  # 读取功能
        return self.__age

    @age.setter  # age = age.setter( age )
    def age(self, value):  # 写入功能
        if value > 30:
            value = 30
        elif value < 20:
            value = 20
        self.__age = value

shuang_er = Wife("双儿", 100)
print(shuang_er.name)
print(shuang_er.age)



# 写法2：只读属性 用的最多
#快捷键：pronp + 回车
class Wife:
    def __init__(self, name=""):
        self.name = name
        # 由类内部确定的数据,类外不能修改
        self.__age = 20

    @property  # age = property( age )
    def age(self):  # 读取功能
        return self.__age


shuang_er = Wife("双儿")
print(shuang_er.name)
print(shuang_er.age)


# 写法3:只写属性  用的最少
#实例变量在类的外部只能修改不能读取
#快捷键：无
class Wife:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    # @property  # age = property( age )
    # def age(self):  # 读取功能
    #     return self.__age
    age = property()

    @age.setter  # age = age.setter( age )
    def age(self, value):  # 写入功能
        if value > 30:
            value = 30
        elif value < 20:
            value = 20
        self.__age = value

shuang_er = Wife("双儿", 100)
print(shuang_er.name)
#print(shuang_er.age)