"""
    重写：
        语法:子类拥有和父类相同的方法
        目的:子类改变父类的行为
"""
class Person:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    def __str__(self):
        return "大爷"

zs = Person("张三", 26)
# 直接打印自定义对象的格式：
# <__main__.Person object at 0x7f9ccf69fe10>
print(zs)
# 在print函数内部,调用的是对象的__str__方法
print(zs.__str__())