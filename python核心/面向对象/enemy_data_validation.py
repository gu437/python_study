"""
练习1：创建敌人类，并保护数据在有效范围内
数据：姓名、攻击力、血量
          0-100  0-500
"""
class Enemy:

    def __init__(self, name="", attakc=0,blood=0):
        self.name=name
        self.attack=attakc
        self.blood=blood

    @property
    def attack(self):
        return self.__attack
    @attack.setter
    def attack(self,value):
        if value>100:
            value=100
        elif value<0:
            value=0
        self.__attack=value

    @property
    def blood(self):
        return self.__blood

    @blood.setter
    def blood(self,value):
        if value>100:
            value=100
        elif value<0:
            value=0
        self.__blood=value


boss=Enemy("A",10,100)
boss.attack=20
print(boss.name)
print(boss.attack)
print(boss.blood)

