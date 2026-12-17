"""
练习1：以面向对象思想,描述下列情景.
小明请保洁打扫卫生
"""

class Names:
    def __init__(self, name=""):
        self.name=name
    def go(self):
        print(self.name,"请来了新保洁")
        a=Cleaning()
        a.cleaning_staff()

class Cleaning:
    def cleaning_staff(self):
        print("新保洁正在打扫卫生")

b=Names("小明")
b.go()

#-----------------------------------------------------------

class Names:
    def __init__(self, name=""):
        self.name=name
        self.cleaning=Cleaning()

    def go(self):
        print(self.name,"请来了保洁")
        self.cleaning.cleaning_staff()


class Cleaning:
    def cleaning_staff(self):
        print("保洁正在打扫卫生")

b=Names("小明")
b.go()

#-----------------------------------------------------------

class Names:
    def __init__(self, name=""):
        self.name=name

    def go(self,c):
        print(self.name,"请来了保洁")
        c.cleaning_staff()

class Cleaning:
    def cleaning_staff(self):
        print("保洁正在打扫卫生")

b=Names("小明")
cleaning=Cleaning()
b.go(cleaning)
































