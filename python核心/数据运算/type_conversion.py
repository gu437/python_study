"""
在 python 中变量没有类型，但关联的对象有类型
    类型转换
        结果 = 转换类型（待转数据）
"""
# 字符串:储存文本
# name = '悟空'
# # 整型:存储整数
# age = 26
# # 浮点类型:储存小数
# score = 6.66
#
# print('1'+'1')#字符串拼接
#
# print(1+1)#数学计算

# input函数的结果一定是字符串
age = int(input('请输入您的年龄：'))
# age+=1#age=age+1
print('明年您' + str(age + 1) + '了')

# 字符串str<-->整数int
resulto1 = int("8")
result02 = str(10)

# 字符串str<-->小数float

# 整数int-->小数float
