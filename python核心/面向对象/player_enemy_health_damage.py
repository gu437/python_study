"""
2.  以面向对象思想,描述下列情景.
    玩家攻击敌人,敌人受伤(根据玩家攻击力，减少敌人血量）
class Player:
    def attack(self,target):
        print("发起攻击")
        target.damage() # 跨类调用

class Enemy:
    def damage(self):
        print("头顶爆字")

p = Player()
e = Enemy()
p.attack(e)
"""

class Player:
    def attack(self,target,force):
        print("发起攻击")
        target.damage(force) # 跨类调用


class Enemy:

    blood=100

    def damage(self,force):
        self.blood-=force
        print("头顶爆字")
        print(f"还剩{self.blood}血量")

p = Player()
e = Enemy()
while True:
    f=int(input("请输入攻击值："))
    p.attack(e,f)
