"""
练习2：创建图形管理器

-- 记录多种图形（圆形、矩形....）

-- 提供计算总面积的方法.

要求：增加新图形，不影响图形管理器.

测试：

    创建图形管理器，存储多个图形对象。
    通过图形管理器，调用计算总面积方法.
"""
class GraphicsController:
    def __init__(self):
        self.list_graphics = []

    def get_total_area(self):
        total_area = 0
        for item in self.list_graphics:
            #编码时调用父
            total_area += item.calculate_area()
            #因为在这里先用了calculate_area()，在后面必须有这个东西
        return total_area

class Graphics:
    def calculate_area(self):
        #在此处规范后续新增元素的方式，第一是能让上面的哪一行可以正常调用，第二是以后不用改这个
        #架构直接按我现在的这个规范进行增加。这两天就确保了后续新增不会动框架，又能确保上行都能正常调用后续新增的方法
        pass

# ------------程序员------------
class Circle(Graphics):
    def __init__(self, r):
        self.r = r

    def calculate_area(self):
        return 3.14 * self.r ** 2

class Rectangle(Graphics):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def calculate_area(self):
        return self.l * self.l

#-------------测试--------------
controller=GraphicsController()
controller.list_graphics.append(Circle(5))
controller.list_graphics.append(Rectangle(2,3))
print(controller.get_total_area())

