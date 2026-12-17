"""
    列表：由一系列变量组成的可变序列容器
        用于存储单一维度的数据
        例如：姓名列表（只存姓名）、年龄列表（只存年龄）
"""

# 创建
# 根据元素       []包裹创建
list_names = ["小明", "小红", "小华", "小康"]
list_ages = [1, 2, 3, 4]
list_sexs = ["男", "女", "女", "男"]
# 根据可迭代对象(将不可变数据改为可变数据)   可迭代对象指可被for的 如:字符串 range 列表
# list() 创建
list_swk = list("孙悟空")
print(list_swk)

# 创建
#   追加 使用.append()方法
list_names.append("张超")
print(list_names)
#   插入 使用.insert(插入位置,插入内容)方法
list_names.insert(0, "李阳")
print(list_names)

# 定位(读取/修改)
list_a_names = ["小明", "小华", "小红"]
#   索引
print(list_a_names[0])
list_names[1] = "洋涛"
#   切片
#通过切片读取数据，会创建新列表存储结果
list_a_names[-2:]
list_a_names[-2:]=["华华","红红"]
#通过切片修改数据，将右侧可迭代对象数据依次存入左侧
list_names[-2:] = ["洋洋","琪琪"]
#使用切片可以做到左右两侧不对等，例如 list_names[1:1]="齐天大圣孙悟空"

#遍历
#  从头到尾获取所有元素
for item in list_a_names:
    #打印列表中第一个字和最后一个字相同的人名
    if item[0]==item[-1]:
        print(item)
#非从头到尾获取所有元素
#倒序查找数据
#这种写法耗内存，因为通过切片读取数据，会创建新列表存储结果
for item in list_names[::-1]:
    print(item)

# len(list_names)-1:从总数减一开始
#-1:不包含负一，包含零
#-1:倒序
for i in range(len(list_names) - 1, -1, -1):
    print(list_names[i])




















