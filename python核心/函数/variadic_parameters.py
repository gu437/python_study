"""
函数参数
    形式参数
"""
# 星号元组形参：将多个实参合并为一个元组
def func01(*p):
    print(p)

func01(1) # (1,)
func01() # ()
func01(1,2,3) # (1, 2, 3)
#func01(p=1)#不支持关键字实参


def func02(**p):
    print(p)
func02(p=1)
func02(1)#不支持位置实参







































