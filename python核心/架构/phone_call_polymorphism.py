"""
请使用面向对象思想描述下列情景：
    小明使用手机打电话,还有可能使用座机....
    封装，继承，多态

"""
class Person:
    def __init__(self, name):
        self.name=name

    def call_up(self,device):
        dialogue=device.chat()
        i_beat=self.name
        return f"{i_beat}打电话说：{dialogue}"

class Communication:
    def chat(self):
        pass



class CellPhone(Communication):
    def __init__(self,greeting):
        self.greeting=greeting

    def chat(self):
        return self.greeting


class Landline(Communication):
    def __init__(self,greeting):
        self.greeting=greeting

    def chat(self):
        return self.greeting

a=Person("小明")
print(a.call_up(CellPhone("你好")))

print("------------------------------")

b=Person("小红")
print(b.call_up(Landline("在不在")))



"""
玩家攻击敌人,敌人受伤(头顶爆字,减少血量),还有可能死亡(通关)
敌人攻击玩家,玩家受伤(碎屏,减少血量),还有可能死亡(充值)
体会：
    攻击完全相同
    受伤部分相同
    死亡完全不同
要求：
    增加了其他角色,敌人/玩家不变
"""
"""
class Player:
    def __init__(self, atk=0):
        self.atk = atk

    def attack(self, target):
        print("发起攻击")
        target.damage(self.atk)

class Enemy:
    def __init__(self, hp=0):
        self.hp = hp

    def damage(self, value):
        print("头顶爆字")
        self.hp -= value

p = Player(50)
e = Enemy(100)
p.attack(e)
"""

class Player:
    def __init__(self, hp=0, atk=0): 

    def attack(self, target):...

    def damage(self, value):
        print("碎屏")
        self.hp -= value
        if self.hp <= 0:
            self.death()

    def death(self):
        print("充值")






class Enemy:
    def __init__(self, hp=0,atk=0):
        self.hp = hp
        self.atk = atk

    def attack(self, target):
        print("发起攻击")
        target.damage(self.atk)

    def damage(self, value):
        print("头顶爆字")
        self.hp -= value
        if self.hp <= 0:
            self.death()

    def death(self):
        print("加分")




# --------------测试--------------
p = Player(200,50)
e = Enemy(100,10)
p.attack(e)
e.attack(p)

p.attack(e)