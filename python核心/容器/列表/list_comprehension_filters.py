"""
    生成10--30之间能被3或者5整除的数字
    [10, 12, 15, 18, 20, 21, 24, 25, 27]
"""
number = []
for i in range(10, 31):
    if i % 3 == 0 or i % 5 == 0:
        number.append(i)
print(number)

number=[i for i in range(10, 31) if i % 3 == 0 or i % 5 == 0]
print(number)

"""
    生成5--20之间的数字平方
    [25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361]
"""
number=[]
for i in range(5,21):
    number.append(i**2)
print(number)

number=[i**2 for i in range(5,21)]
print(number)

"""
    推导式就是将对数据的操作与筛选，统一压缩在一起，
    推导式内部将经过操作与筛选的最终数据赋值给推导式
    内部的变量，最终该变量被赋值的数据一一给到最外围的列表，
    从而创建出一个新列表
    列表推导式 = [操作 + 循环 + 筛选] → 一句话生成新列表
    筛选可以没有，操作，也可以不操作
"""



