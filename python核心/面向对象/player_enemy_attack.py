"""
    练习2：以面向对象思想，描述下列情景.
    玩家攻击敌人，敌人受伤(头顶爆字).
"""
class Players:
    def __init__(self, name=""):
        self.name=name

    def attack(self,enemy):
        print(self.name,"开始攻击")
        enemy.hit()


class Enemy:
    def hit(self):
        print("头顶爆字")

a=Players("小明")
b=Enemy()
a.attack(b)

"""
    练习3：以面向对象思想,描述下列情景.
    玩家攻击敌人,敌人受伤(根据玩家攻击力，减少敌血量
"""



"""
    练习4：以面向对象思想,描述下列情景.
    
    张无忌教赵敏九阳神功
    
    赵敏教张无忌玉女心经
    
    张无忌工作挣了5000元
    
    赵敏工作挣了10000元
"""

















































