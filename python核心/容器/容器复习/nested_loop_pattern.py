"""
    for-for
"""
# 外层循环执行1次，内层循环执行多次
#       控制行            控制列
for r in range(2):  # 0    1
    for c in range(5):  # 01234   01234
        print("*", end=" ")
    print()  # 换行   行


#不使用循环时
print("*", end = " ")
print("*", end = " ")
print("*", end = " ")
print("*", end = " ")
print("*", end = " ")
print() # 换行
print("*", end = " ")
print("*", end = " ")
print("*", end = " ")
print("*", end = " ")
print("*", end = " ")


#套一层循环，近一步可以换为  一次循环
for i in range(5):
    print("*", end = " ")
print()#换行
for i in range(5):
    print("*", end = " ")
print()


#再套一层循环，近一步换为   两次循环
for a in range(2):
    for i in range(5):
        print("*", end=" ")
    print()

