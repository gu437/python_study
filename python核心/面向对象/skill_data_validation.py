"""
练习2：创建技能类，并保护数据在有效范围内
数据：技能名称、冷却时间、攻击力度、消耗法力(只读)
          0 -- 120    0 -- 200    100 -- 100
"""
class Skill:

    def __init__(self,name="",cooldown=0,attack=0,consume_mana=0):
        #公开实例变量
        self.name=name
        #属性
        self.cooldown=cooldown
        self.attack=attack
        #私有实例变量（+只读属性）
        self.__consume_mana=consume_mana

    @property
    def cooldown(self):
        return self.__cooldown

    @cooldown.setter
    def cooldown(self,value):
        if value >= 120:
            value = 120
        elif value < 0:
            value = 0
        self.__cooldown = value

    @property
    def attack(self):
        return self.__attack

    @attack.setter
    def attack(self, value):
        if value >= 200:
            value = 200
        elif value < 0:
            value = 0
        self.__attack = value

    @property
    def consume_mana(self):
        return self.__consume_mana

gude=Skill("降龙十八掌",60,200,100)
print(gude.name)
print(gude.cooldown)
print(gude.attack)
print(gude.consume_mana)
