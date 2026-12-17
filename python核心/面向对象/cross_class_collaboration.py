"""
    跨类调用
        两个类互相调用（协作）

"""
#以面向对象的思想，描述情景：老张开车去东北
#写法一：直接创建对象
#语义：老张每次开一辆新车去东北
class Person:
    def __init__(self, name=""):
        self.name = name

    def go_to(self, position):
        print("去", position)
        #调用Car类
        car = Car()
        car.run()

class Car:
    def run(self):
        print("汽车嘟嘟嘟...在行驶")

# 老张开车去东北
zl = Person("老张")
zl.go_to("东北")
#真实情况，按代码来讲每一次从某地到某地都是换一辆新车因为·每次都要重新调用Car类，每次调用都是创建一个新值
zl.go_to("北京")


#写法二：在构造函数中创建对象
#语义：老张，这辈子和它创建出来时一同创建的车绑死了
class Person:
    def __init__(self, name=""):
        self.name = name
        # 一个人只执行一次构造函数
        self.car = Car()

    def go_to(self, position):
        print(self.name, "去", position)
        self.car.run()

class Car:
    def run(self):
        print("汽车嘟嘟嘟...在行驶")

zl = Person("老张")
zl.go_to("东北")
zl.go_to("北京")


#写法三：不创建对象，通过参数传递对象
# 语义：老张用交通工具去
class Person:
    def __init__(self, name=""):
        self.name = name

    def go_to(self, position, vehicle):
        print(self.name, "去", position)
        vehicle.run()

class Car:

    def run(self):
        print("汽车嘟嘟嘟...在行驶")

zl = Person("老张")
car = Car()
zl.go_to("东北", car)