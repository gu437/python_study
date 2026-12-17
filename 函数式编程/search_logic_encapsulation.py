"""
函数式编程思想:
    适用性:
        多个函数,主体逻辑相同,但核心算法不同.
    步骤:
        1."封装":根据需求将多个变化点分别定义到函数中
        2."继承"
        3."多态"
"""
list01 = [43,54,65,76,8,9]
# 需求:查找第一个小于10的数字
def find_single_lt_10():
    for item in list01:
        if item < 10:
            return item

# 需求:查找第一个大于20的数字
def find_single_gt_20():
    for item in list01:
        if item > 20:
            return item