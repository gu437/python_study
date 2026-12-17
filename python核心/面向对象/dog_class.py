"""
练习1：创建狗类，实例化两个对象并调用其函数，画出内存图。
数据：品种、昵称、身长、体重
行为：吃(体重增长1)
"""

class dog:
    def __init__(self,brand,nick_name,height,weight):
        self.brand=brand
        self.nick_name=nick_name
        self.height=height
        self.weight=weight

    def behavior(self):
        self.weight+=1
        print(f"{self.nick_name}现在的体重是{self.weight}")
a=dog("金毛","大黄","50cm",20)

a.behavior()



































