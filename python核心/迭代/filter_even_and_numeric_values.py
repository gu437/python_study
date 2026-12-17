"""
练习1：定义函数,在列表中找出所有偶数
[43,43,54,56,76,87,98]

练习2：定义函数,在列表中找出所有数字
[43,"悟空",True,56,"八戒",87.5,98]
"""
list_1=[43,43,54,56,76,87,98]

def find():
    result=[]
    for item in list_1:
        if item%2==0:
            result.append(item)
    return result

data=find()
for item in data:
    print(item)

def find():
    result=[]
    for item in list_1:
        if item%2==0:
            yield item

data=find()#调函数不执行函数体，但返回生成器对象 
for item in data:
    print(item)


list02 = [43, "悟空", True, 56, "八戒", 87.5,98]

def find_all_number():
    for item in list02:
        if type(item) in (int,float):
            yield item

for number in find_all_number():
    print(number)