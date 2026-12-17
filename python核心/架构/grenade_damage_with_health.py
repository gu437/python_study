"""
手榴弹爆炸，有爆炸伤害，有被炸到的人，被炸到的人减血量
"""

#--------------架构----------------

#爆炸
class Grenade:
    def __init__(self,attack=0):
        self.attack=attack

    def explode(self,target):
        print("爆炸了")
        target.damage(self.attack)

#减血
class AttackTarget:
    def __init__(self,hp=0):
        self.hp=hp

    def damage(self,attack):
        self.hp-=attack


#-------------------程序员-------------------
class Player(AttackTarget):
    def damage(self,value):
        super().damage(value)


class Enemy(AttackTarget):
    def damage(self,value):
        super().damage(value)

#--------------调用---------------
g=Grenade(100)

p=Player(200)
g.explode(p)
print(p.hp)
print("----------------")
e=Enemy(100)
g.explode(e)
print(e.hp)






