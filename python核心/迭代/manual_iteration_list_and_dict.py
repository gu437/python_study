"""
创建列表,使用迭代思想,打印每个元素.

创建字典,使用迭代思想,打印每个键值对.
"""
list_1=[1,2,3]
iterator=list_1.__iter__()
while True:
    try:
        item=iterator.__next__()
        print(item)
    except StopIteration:
        break

print("==========================")

dict_1={"a":1,"b":2,"c":3}
iterator=dict_1.items().__iter__()
while True:
    try:
        item=iterator.__next__()
        print(item)
    except StopIteration:
        break

print("==========================")

dict_1={"a":1,"b":2,"c":3}
iterator=dict_1.__iter__()
while True:
    try:
        key=iterator.__next__()
        print(key,dict_1[key])
    except StopIteration:
        break