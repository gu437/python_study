"""
函数参数
    实际参数
        位置实参
        关键字实参
    形式参数
        位置形参
        默认形参
        星号元组形参
        双星号字典形参
"""

# 命名关键字形参：要求实参必须是关键字实参
def func01(*args, p):
    print(args)
    print(p)

func01(10, 20, p=30)


# 命名关键字形参+默认形参
def func02(*args, p=0):
    print(args)
    print(p)

func02(10, 20)
func02(10, 20,p=66)


def func03(*,p=0):
    print(p)
func03(p=3)

def func03(p1, *, p2=0):
    print(p1)
    print(p2)



print()





