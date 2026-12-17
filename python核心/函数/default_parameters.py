"""
    函数参数
        形式参数
"""

#默认形参：实参可选
def func01(p1=True,p2="",p3=0):
    print(p1)
    print(p2)
    print(p3)

func01(False,"a",10)
func01()

func01(p2="b")


# 默认形参：实参可选
# 注意：必须从右向左依次存在
def func01(p1=True, p2="", p3=0):
    print(p1)
    print(p2)
    print(p3)

# 位置形参:实参必填
def func02(p1):
    print(p1)

func02(1)




















































