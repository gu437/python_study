"""
    while - 循环计数
        三大要素
            开始/结束/间隔
"""
from itertools import count

#om collections.abc import coroutine

# counut = 0  # 开始
# while counut < 5:
#     print('跑圈')  # 0、1、2、3、4
#     counut += 1  # 间隔

"""
练习2:
在终端中显示0、1、2、3
在终端中显示2、3、4、5、6
在终端中显示1、3、5、7
在终端中显示8、7、6、5、4
在终端中显示-1、-2、-3、-4、-5
"""

#在终端中显示0、1、2、3
counut = 0
while counut < 4:
    print(counut)
    counut+=1
print('============================')
#在终端中显示2、3、4、5、6
counut = 2
while counut < 7:
    print(counut)
    counut+=1
print('============================')
#在终端中显示1、3、5、7
counut = 1
while counut < 8:
    if counut % 2!=0:
        print(counut)
    counut+=1
print('============================')
#在终端中显示8、7、6、5、4
counut = 8
while 3< counut < 9:
    print(counut)
    counut-=1
print('============================')
#在终端中显示-1、-2、-3、-4、-5
counut = -1
while -6< counut < 0:
    print(counut)
    counut-=1


















