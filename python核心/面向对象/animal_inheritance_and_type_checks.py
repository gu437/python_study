"""
创建子类：狗(跑)，鸟类(飞)

创建父类：动物(吃)

体会子类复用父类方法

体会 isinstance 、 issubclass 与 type 的作用.
"""
class Father:
    def action(self):
        print("吃")

class Dog(Father):
    def action_dog(self):
        print("跑")

class Bird(Father):
    def action_bird(self):
        print("飞")

a=Dog()
a.action()

b=Bird()
b.action()

print("============================")

print(isinstance(a, Dog))
print(isinstance(a, Bird))

print("============================")

print(issubclass(Bird, Dog))
print(issubclass(Bird, Father))

print("============================")

print(type(a) == Dog)
print(type(a) == Bird)
print(type(a) == Father)